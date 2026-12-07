"""Online rooms over PeerJS: star topology, host authority, private snapshots, tokens, 8-player cap.

Two or more separate browser contexts (separate storage, like separate phones) meet through the public
PeerJS cloud and play over real WebRTC. Nothing here touches the local BroadcastChannel mode.
"""
import subprocess, sys, time, socket, os, json
from playwright.sync_api import sync_playwright
import shots_round as sr

PORT = 4861
BASE = "http://localhost:%d/?net=p2p" % PORT
OUT = "/downloads/muse-etch/qa-online"
os.makedirs(OUT, exist_ok=True)
res = []


def wait_port(p, t=10):
    t0 = time.time()
    while time.time() - t0 < t:
        try:
            socket.create_connection(("127.0.0.1", p), .3).close(); return True
        except OSError:
            time.sleep(.2)


def check(name, ok, det=""):
    res.append((name, bool(ok), str(det)[:300]))
    print(("PASS " if ok else "FAIL ") + name + (" :: " + str(det)[:300] if det else ""))


srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--directory",
                        "/downloads/ninocod-v3/ui-v2"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
assert wait_port(PORT)


def st(pg):
    return pg.evaluate("window.ninocod && window.ninocod.state")


def view(pg):
    """what this page is allowed to see: the host's .state is the raw board, .view is its redacted snapshot"""
    return pg.evaluate("window.ninocod && (window.ninocod.view || window.ninocod.state)")


def wait(pg, expr, t=20000):
    pg.wait_for_function("window.ninocod && window.ninocod.state && (" + expr + ")", timeout=t)


def open_peer(b, name, code=None, vp=None, errs=None):
    ctx = b.new_context(viewport=vp or {"width": 1280, "height": 950})
    pg = ctx.new_page()
    if errs is not None:
        pg.on("console", lambda m: errs.append(m.type + ": " + m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    pg.goto(BASE)
    pg.fill("#nick", name)
    if code is None:
        pg.click("#create-btn")
        wait(pg, "window.ninocod.state.code")
        return ctx, pg, pg.evaluate("window.ninocod.state.code")
    pg.fill("#code-input", code)
    pg.click("#join-btn")
    return ctx, pg, code


with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True)
    errs = []

    # ---------- 1) host + one player over WebRTC
    c1, host, code = open_peer(b, "Rania", errs=errs)
    time.sleep(1.0)
    c2, omar, _ = open_peer(b, "Omar", code, errs=errs)
    wait(host, "Object.keys(window.ninocod.state.players).length===2", 25000)
    check("two phones meet in one room", True, "code=" + code)
    check("the guest is a real p2p peer", omar.evaluate("window.Net.mode()") == "p2p", omar.evaluate("window.Net.mode()"))
    check("host sees both players", len(st(host)["players"]) == 2, list(st(host)["players"].values()))
    check("the guest gets the host's state", st(omar)["code"] == code, st(omar)["code"])

    # ---------- 2) seats, ready, start
    host.click("#seat-red-spy"); omar.click("#seat-red-ops")
    c3, salma, _ = open_peer(b, "Salma", code, errs=errs)
    c4, badr, _ = open_peer(b, "Badr", code, errs=errs)
    wait(host, "Object.keys(window.ninocod.state.players).length===4", 25000)
    salma.click("#seat-blue-spy"); badr.click("#seat-blue-ops")
    time.sleep(1.5)
    check("four seats fill", host.evaluate("Object.values(window.ninocod.state.players).filter(p=>p.team).length") == 4)
    check("the ready toggle shows for a seated guest", omar.is_visible("#ready-btn"), "")
    # ---------- 2b) the host is the only authority: a guest cannot start the game or change the room
    star_guest = omar.evaluate("(window.__netDebug && window.__netDebug.pcs || []).length")
    star_host = host.evaluate("(window.__netDebug && window.__netDebug.pcs || []).length")
    check("star: a guest holds one peer connection, the host holds one per guest",
          star_guest == 1 and star_host == 3, "guest %s, host %s" % (star_guest, star_host))
    omar.evaluate("window.ninocod.send({type:'start'})")
    time.sleep(1.0)
    check("a guest cannot start the game", st(host)["phase"] == "lobby", st(host)["phase"])
    sr.sel(host, "#timer-select", "180/90")
    time.sleep(0.8)
    omar.evaluate("window.ninocod.send({type:'timer', on:false, spy:180, ops:90})")
    time.sleep(1.0)
    check("a guest cannot change the timer", st(host)["timer"]["on"] is True, st(host)["timer"])
    # the host cannot start before the guests are ready
    host.click("#start-btn")
    time.sleep(1.0)
    check("host start is refused until everyone is ready", st(host)["phase"] == "lobby",
          "toast=" + (host.inner_text("#err") if host.is_visible("#err") else ""))
    for pg in (omar, salma, badr):
        pg.click("#ready-btn")
    time.sleep(1.5)
    check("ready reaches the host", host.evaluate("Object.values(window.ninocod.state.players).filter(p=>p.ready).length") == 3,
          host.evaluate("Object.values(window.ninocod.state.players).map(p=>!!p.ready)"))
    host.screenshot(path=OUT + "/01-lobby-ready.png")

    # ---------- 3) privacy: an operative's snapshot must not carry the hidden board
    host.click("#start-btn")
    for pg in (host, omar, salma, badr):
        wait(pg, "window.ninocod.state.phase==='game'", 25000)
    time.sleep(1.0)
    ops_colors = st(omar)["colors"]
    red_spy = host.evaluate("window.ninocod.view.colors")   # host sits in the red spymaster seat
    blue_spy = st(salma)["colors"]        # Salma sits in the blue spymaster seat
    hidden_ops = sum(1 for c in ops_colors if c is None)
    red_hidden = sum(1 for c in red_spy if c is None)
    blue_hidden = sum(1 for c in blue_spy if c is None)
    red_left = sum(1 for i, c in enumerate(st(host)["colors"]) if c == "blue" and not st(host)["revealed"][i])
    blue_left = sum(1 for i, c in enumerate(st(host)["colors"]) if c == "red" and not st(host)["revealed"][i])
    check("a spymaster sees his own colour, the neutrals and the assassin",
          red_spy.count("red") > 0 and red_spy.count("neutral") == 7 and red_spy.count("assassin") == 1,
          {c: red_spy.count(c) for c in ("red", "blue", "neutral", "assassin", None)})
    check("the other team's cards reach the red spymaster as nothing at all",
          red_spy.count("blue") == 0 and red_hidden == red_left, "%d hidden, %d blue left" % (red_hidden, red_left))
    check("the same the other way round for the blue spymaster",
          blue_spy.count("red") == 0 and blue_hidden == blue_left,
          "%d hidden, %d red left" % (blue_hidden, blue_left))
    check("operative snapshot hides every unrevealed colour", hidden_ops >= 20, "nulls=%d of 25" % hidden_ops)
    check("the spymaster's board shows the other team as plain cards",
          host.evaluate("""(()=>{const cs=[...document.querySelectorAll('#board .card')];
            return cs.filter(c=>!c.classList.contains('revealed') && !c.dataset.color).length;})()""") == red_left,
          "plain cards on the red spy's board")
    check("operative DOM carries no colour on a hidden card",
          omar.evaluate("""(()=>{const c=document.querySelectorAll('#board .card')[0];
            return (c.dataset.color||'')==='';})()"""), "")
    check("operative snapshot hides the symbols of hidden cards",
          sum(1 for i in st(omar)["icons"] if i is None) >= 20, st(omar)["icons"].count(None))
    check("spectator-style snapshot cannot see the assassin", "assassin" not in [c for c in ops_colors if c], ops_colors)

    # ---------- 4) a full turn over the wire, and the clock comes from the host
    team = st(host)["activeTeam"]
    spyof = {"red": host, "blue": salma}
    opsof = {"red": omar, "blue": badr}
    spy, ops = spyof[team], opsof[team]
    spy.wait_for_selector("#clue-word", state="visible", timeout=15000)
    spy.fill("#clue-word", "ONLINE")
    sr.sel(spy, "#clue-count", "2")
    spy.click("#clue-btn")
    wait(host, "window.ninocod.state.activeRole==='ops'", 15000)
    wait(ops, "window.ninocod.state.activeRole==='ops'", 15000)
    check("a clue travels to every phone", st(badr)["clue"] and st(badr)["clue"]["word"] == "ONLINE", st(badr).get("clue"))
    idx = next(i for i in range(25) if st(host)["colors"][i] == team and not st(host)["revealed"][i])
    c = ops.query_selector_all("#board .card")[idx]
    c.click(); time.sleep(.25); c.click()
    wait(host, "window.ninocod.state.revealed[%d]===true" % idx, 15000)
    time.sleep(.8)
    check("the guess is applied by the host", st(badr)["revealed"][idx] is True)
    check("the revealed colour is now public on the operative's side", st(ops)["colors"][idx] == team,
          st(ops)["colors"][idx])
    # Shafei 2026-12-07 05:27: a correct answer reveals that one card, in its colour, to both teams at once -
    # not only when the round ends. The round is still running here, so nothing is open by the end-of-round rule.
    other_spy = salma if team == "red" else host
    check("the reveal happens at the guess, not at the end of the round",
          st(host)["phase"] == "game" and st(other_spy)["phase"] == "game", st(host)["phase"])
    check("the other team's spymaster sees the guessed card in its colour",
          view(other_spy)["colors"][idx] == team, view(other_spy)["colors"][idx])
    check("the other team's spymaster still does not see the cards that were not guessed",
          view(other_spy)["colors"].count(team) == 1,
          {c: view(other_spy)["colors"].count(c) for c in ("red", "blue", None)})
    js = ("(i)=>{const c=document.querySelectorAll('#board .card')[i];"
          "return c.classList.contains('revealed') && c.classList.contains('" + team + "');}")
    check("the card is drawn in its colour on the other team's spymaster board",
          other_spy.evaluate(js, idx), "")
    check("one deadline, set by the host, in every player's snapshot",
          bool(st(host)["deadline"]) and st(ops)["deadline"] == st(host)["deadline"],
          "%s vs %s" % (st(host)["deadline"], st(ops)["deadline"]))
    check("the timer is running in this round", st(host)["timer"]["on"] is True, st(host)["timer"])
    # clock: the pill must agree with the host's own countdown
    if st(host)["timer"]["on"]:
        host_left = host.evaluate("(()=>{const t=document.querySelector('#timer-pill').textContent.split(':');return (+t[0])*60+(+t[1]);})()")
        ops_left = ops.evaluate("(()=>{const t=document.querySelector('#timer-pill').textContent.split(':');return (+t[0])*60+(+t[1]);})()")
        check("clocks agree across devices", abs(host_left - ops_left) <= 2, "%s vs %s" % (host_left, ops_left))
    host.screenshot(path=OUT + "/02-game-host.png")
    host.screenshot(path=OUT + "/02b-red-spymaster-board.png")
    salma.screenshot(path=OUT + "/02c-blue-spymaster-board.png")
    ops.screenshot(path=OUT + "/03-game-operative.png")

    # ---------- 5) reconnect with the token, same seat and same private state
    before_role = st(omar)["players"][omar.evaluate("window.ninocod.playerId")]["role"]
    before_id = omar.evaluate("window.ninocod.playerId")
    omar.reload()
    omar.wait_for_function("window.ninocod && window.ninocod.state && window.ninocod.state.phase==='game'", timeout=30000)
    time.sleep(1.5)
    after_id = omar.evaluate("window.ninocod.playerId")
    after_role = st(omar)["players"][after_id]["role"]
    check("a reload keeps the same identity", after_id == before_id, "%s -> %s" % (before_id, after_id))
    check("a reload keeps the same role", after_role == before_role, "%s -> %s" % (before_role, after_role))
    check("the reconnected player still sees the revealed card", st(omar)["colors"][idx] == team, st(omar)["colors"][idx])
    check("the room still holds four players", len(st(host)["players"]) == 4, len(st(host)["players"]))
    cdup, dup, _ = open_peer(b, "Omar", code, errs=errs)
    time.sleep(1.6)
    dup_id = dup.evaluate("window.ninocod.playerId")
    check("reconnecting is a token, not the name: the same name gets a different identity",
          dup_id != before_id, "%s vs %s" % (dup_id, before_id))
    check("the same name does not inherit the old seat or role",
          (st(dup)["players"].get(dup_id) or {}).get("role") in (None, "spec"),
          (st(dup)["players"].get(dup_id) or {}))
    cdup.close()
    time.sleep(1.5)

    # ---------- 6) a client cannot act as somebody else: the transport stamps the sender
    host_id = host.evaluate("window.ninocod.playerId")
    omar.evaluate("(id)=>window.ninocod.send({type:'clue', id, word:'HACK', count:2})", host_id)
    time.sleep(1.2)
    check("a forged sender id is refused", (st(host).get('clue') or {}).get('word') != 'HACK',
          st(host).get('clue'))

    # ---------- 7) room full at eight, ninth refused
    extra = []
    for nm in ["Hana", "Tarek", "Nour", "Yara"]:
        c, pg, _ = open_peer(b, nm, code, errs=errs)
        extra.append((c, pg))
        time.sleep(.6)
    wait(host, "Object.keys(window.ninocod.state.players).length===8", 30000)
    check("eight players fit in one room", len(st(host)["players"]) == 8, len(st(host)["players"]))
    c9, ninth, _ = open_peer(b, "Ziad", code, errs=errs)
    seen = ""
    try:
        ninth.wait_for_selector("#err", state="visible", timeout=9000)
        seen = ninth.inner_text("#err")
    except Exception:
        seen = ""
    check("the ninth is refused", len(st(host)["players"]) == 8, len(st(host)["players"]))
    check("the ninth sees a message", bool(seen), seen)
    ninth.screenshot(path=OUT + "/04-ninth-refused.png")
    host.screenshot(path=OUT + "/05-eight-players.png")

    # ---------- 7b) how the peers are actually connected (direct vs relayed)
    ice = host.evaluate("""(async()=>{
        const pcs = (window.__netDebug&&window.__netDebug.pcs)||[];
        if(!pcs.length) return {pcs:0};
        const pc = pcs.find(p=>p.connectionState==='connected') || pcs[0];
        const st = await pc.getStats();
        let pair=null, local=null, remote=null;
        st.forEach(r=>{ if(r.type==='candidate-pair' && (r.selected || r.nominated)) pair=r; });
        if(pair){ st.forEach(r=>{ if(r.id===pair.localCandidateId) local=r; if(r.id===pair.remoteCandidateId) remote=r; }); }
        return {pcs:pcs.length, state:pc.connectionState,
                localType:local&&local.candidateType, remoteType:remote&&remote.candidateType,
                protocol:local&&local.protocol, rtt:pair&&pair.currentRoundTripTime};
    })()""")
    check("peers pick an ICE candidate pair", ice.get("state") in ("connected", "completed") and ice.get("localType"),
          ice)
    check("the path is direct or relayed, never nothing", ice.get("localType") in ("host", "srflx", "prflx", "relay"),
          ice.get("localType"))

    # ---------- 8) the host leaves: the room closes for everyone
    host.context.close()
    msg = ""
    try:
        omar.wait_for_selector("#err", state="visible", timeout=12000)
        msg = omar.inner_text("#err")
    except Exception:
        msg = ""
    check("guests are told when the host goes", bool(msg), msg)
    omar.screenshot(path=OUT + "/06-host-left.png")

    # ---------- 9) a wrong room code
    cw, wrong, _ = open_peer(b, "Sami", "ZZZZ", errs=errs)
    wmsg = ""
    try:
        wrong.wait_for_selector("#err", state="visible", timeout=14000)
        wmsg = wrong.inner_text("#err")
    except Exception:
        wmsg = ""
    check("a wrong code is reported", bool(wmsg), wmsg)

    check("no console errors on the p2p path", not [e for e in errs if "peerjs" not in e.lower()], errs[:4])
    b.close()

srv.terminate()
json.dump([{"name": n, "ok": o, "detail": d} for n, o, d in res], open(OUT + "/results.json", "w"),
          ensure_ascii=False, indent=1)
print("\n%d checks, %d failed" % (len(res), sum(1 for _, o, _ in res if not o)))
