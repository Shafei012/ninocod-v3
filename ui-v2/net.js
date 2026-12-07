/* net.js - the transport under a ninocod room.
 *
 * Two modes, same interface:
 *   local : BroadcastChannel, the tabs of one browser (the default; nothing about it changes)
 *   p2p   : PeerJS star around the host. The host is the only authority: it owns the whole game state,
 *           validates every action, and sends each player their own snapshot over that player's own
 *           connection. Clients never talk to each other.
 *
 * The host's peer id is "ninocod-<room code>", so the four-letter code is all a player needs.
 * Signalling is the free public PeerJS cloud; media/data then goes peer-to-peer over WebRTC.
 *
 * ICE: STUN only by default. To add a TURN relay, define window.NINO_ICE before this file loads:
 *   window.NINO_ICE = { iceServers: [ {urls:"stun:..."}, {urls:"turn:...", username:"...", credential:"..."} ] };
 * No credentials are stored in this repo.
 *
 * Interface (game.js is the only caller):
 *   Net.open({code, host, onMessage, onPeer, onHostLost, onError, onAssigned})  -> channel
 *   channel.send(msg)            client -> host
 *   channel.broadcast(msg)       host -> every player
 *   channel.sendTo(playerId,msg) host -> one player
 *   channel.close()
 */
(function () {
  "use strict";

  var PREFIX = "ninocod-";
  /* test hook: the live RTCPeerConnections, so a check can read the chosen ICE candidate pair */
  window.__netDebug = window.__netDebug || { pcs: [] };
  var STUN = [
    { urls: ["stun:stun.l.google.com:19302", "stun:global.stun.twilio.com:3478"] }
  ];
  var ICE = (window.NINO_ICE && window.NINO_ICE.iceServers) || STUN;
  var JOIN_TIMEOUT = 12000;   /* how long a client waits for the host to answer */
  var PEER_OPTIONS = { debug: 0, config: { iceServers: ICE } };

  function mode() {
    var q = new URLSearchParams(location.search).get("net");
    if (q === "p2p" || q === "local") { try { sessionStorage.setItem("ninocod-net", q); } catch (e) {} return q; }
    try { return sessionStorage.getItem("ninocod-net") || "local"; } catch (e) { return "local"; }
  }

  /* ---------------- local: the original BroadcastChannel bus ---------------- */
  function openLocal(o) {
    var chan = new BroadcastChannel(PREFIX + o.code);
    chan.onmessage = function (ev) {
      var m = ev.data;
      if (!m) return;
      if (o.host) o.onMessage(m, m.id || null);
      else o.onMessage(m, null);
    };
    return {
      mode: "local",
      isHost: !!o.host,
      send: function (m) { chan.postMessage(m); },
      broadcast: function (m) { chan.postMessage(m); },
      /* one browser: there is no private channel. Private snapshots are only enforced in p2p mode. */
      sendTo: function (id, m) { chan.postMessage(m); },
      close: function () { try { chan.close(); } catch (e) {} }
    };
  }

  /* ---------------- p2p: PeerJS, host in the middle ---------------- */
  function openHost(o) {
    var peer = null, conns = {}, byPlayer = {}, closed = false, retried = false;

    function start() {
      peer = new Peer(PREFIX + o.code, PEER_OPTIONS);

      peer.on("open", function () { if (o.onReady) o.onReady(peer.id); });

      peer.on("connection", function (conn) {
        conn.on("data", function (m) { onData(conn, m); });
        conn.on("close", function () { drop(conn); });
        conn.on("error", function () { drop(conn); });
        conn.on("open", function () {
          conns[conn.peer] = conn;
          /* the player identifies itself with a token before anything else is accepted */
          conn.__player = null;
        });
      });

      peer.on("error", function (e) {
        var type = e && e.type;
        if (type === "unavailable-id" && !retried) {
          retried = true;
          try { peer.destroy(); } catch (_) {}
          o.onError("err_code_taken");
          return;
        }
        if (type === "peer-unavailable" || type === "network" || type === "server-error" || type === "socket-error") {
          o.onError("err_net");
        }
      });

      peer.on("disconnected", function () {
        if (!closed) { try { peer.reconnect(); } catch (e) {} }
      });
    }

    function onData(conn, m) {
      if (!m || typeof m !== "object") return;
      if (m.type === "hello") {
        var id = o.onHello({ token: m.token, name: m.name, sym: m.sym, seat: m.seat, conn: conn.peer });
        if (!id) {
          try { conn.send({ type: "error", key: "err_room_full" }); } catch (e) {}
          /* let the refusal reach the player before the channel goes */
          setTimeout(function () { try { conn.close(); } catch (e) {} }, 600);
          return;
        }
        /* one live connection per player: a rejoin replaces the old one */
        var old = byPlayer[id];
        if (old && conns[old] && conns[old] !== conn) { try { conns[old].close(); } catch (e) {} delete conns[old]; }
        conn.__player = id;
        byPlayer[id] = conn.peer;
        conns[conn.peer] = conn;
        if (conn.peerConnection) { try { window.__netDebug.pcs.push(conn.peerConnection); } catch (e) {} }
        o.onPeer(id, true);
        /* only now can the host reach this player: anything sent during onHello would be dropped */
        if (o.onJoined) o.onJoined(id);
        return;
      }
      var pid = conn.__player;
      if (!pid) return;                 /* nothing is accepted before hello */
      m.id = pid;                       /* the transport decides who you are, never the message */
      o.onMessage(m, pid);
    }

    function drop(conn) {
      var pid = conn.__player;
      delete conns[conn.peer];
      if (pid && byPlayer[pid] === conn.peer) { delete byPlayer[pid]; o.onPeer(pid, false); }
    }

    start();

    return {
      mode: "p2p",
      isHost: true,
      send: function () {},
      broadcast: function (m) {
        for (var p in conns) { try { conns[p].send(m); } catch (e) {} }
      },
      sendTo: function (id, m) {
        var p = byPlayer[id];
        if (p && conns[p]) { try { conns[p].send(m); } catch (e) {} }
      },
      close: function () {
        closed = true;
        for (var p in conns) { try { conns[p].close(); } catch (e) {} }
        try { peer.destroy(); } catch (e) {}
      }
    };
  }

  function openClient(o) {
    var peer = null, conn = null, closed = false, lostTimer = null, opened = false;

    peer = new Peer(PEER_OPTIONS);

    function fail(key) { if (!closed) o.onError(key); }

    peer.on("open", function () {
      conn = peer.connect(PREFIX + o.code, { reliable: true, metadata: { v: 1 } });
      conn.on("open", function () {
        opened = true;
        clearTimeout(lostTimer);
        /* a client has exactly one peer connection, and it is to the host: that is the star */
        if (conn.peerConnection) { try { window.__netDebug.pcs.push(conn.peerConnection); } catch (e) {} }
        conn.send({ type: "hello", token: o.token, name: o.name, sym: o.sym, seat: o.seat });
      });
      conn.on("data", function (m) { if (m && typeof m === "object") o.onMessage(m, null); });
      conn.on("close", function () { if (!closed) o.onHostLost(); });
      conn.on("error", function () { if (!closed) o.onHostLost(); });
    });

    peer.on("error", function (e) {
      var t = e && e.type;
      if (t === "peer-unavailable") fail("err_room_notfound");
      else if (t === "network" || t === "server-error" || t === "socket-error") fail("err_net");
    });

    /* the host's tab is gone: the signalling socket drops and the data channel closes */
    peer.on("disconnected", function () { if (!closed && opened) o.onHostLost(); });
    peer.on("close", function () { if (!closed && opened) o.onHostLost(); });

    /* if the host never answers, say so instead of spinning */
    lostTimer = setTimeout(function () { if (!opened && !closed) fail("err_code"); }, JOIN_TIMEOUT);

    return {
      mode: "p2p",
      isHost: false,
      send: function (m) { if (conn && opened) { try { conn.send(m); } catch (e) {} } },
      broadcast: function () {},
      sendTo: function () {},
      close: function () {
        closed = true;
        clearTimeout(lostTimer);
        try { if (conn) conn.close(); } catch (e) {}
        try { peer.destroy(); } catch (e) {}
      }
    };
  }

  function open(o) {
    return (mode() === "p2p" && window.Peer) ? (o.host ? openHost(o) : openClient(o)) : openLocal(o);
  }

  window.Net = { open: open, mode: mode, prefix: PREFIX, ice: ICE };
})();
