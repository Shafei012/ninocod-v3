# Vendored libraries

## peerjs.min.js

- Package: `peerjs` (PeerJS WebRTC client)
- Version: 1.5.4
- Source: https://unpkg.com/peerjs@1.5.4/dist/peerjs.min.js
- SHA-256: `ad5d8870d1e389914f9cba8d35be313c4327c69ee0a221e482e9bf7621136fe5`
- Size: 92,865 bytes
- License: MIT (https://github.com/peers/peerjs/blob/master/LICENSE)
- Exposes `window.Peer` and `window.peerjs`.

Why vendored: the online-rooms work needs PeerJS with no npm install, no account and no paid server. One file in the
repo keeps the game runnable from a plain static folder. The public PeerJS cloud (`0.peerjs.com`) is the signalling
server; nothing else is hosted.

Note: the file ends with a `sourceMappingURL` comment for `peerjs.min.js.map`, which is not vendored. That only
produces a devtools warning when the console is open; the library itself is unaffected. The bytes are otherwise
identical to the published file, so the hash above can be checked against upstream.
