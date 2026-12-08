# ninocod build roadmap

## Done
- Rules engine, lobby, rooms, Arabic/English, spymaster board, clock, tests (V4 smoke, full round, scenarios).
- Ink symbol set (chroma-key pipeline) + assassin set (6 random symbols).
- Word face = back of the same card (H1 Cormorant Garamond + Noto Naskh Arabic, optical centring).
- Theme system (below).
- Card art: no bottom kraft strip anywhere (2026-12-06); faces + word paper regenerated strip-free.

## Theme system (2026-12-05)
Everything visual for cards lives in ONE folder: `themes/<name>/`
- `theme.js` config (name, colours, symbols folder, paper, fonts, assassin list, rules)
- `fonts/` woff2 (OFL), `symbols/` (normal + assassin), `paper/`, `source/` raw renders, `OFL-NOTES.md`
Engine: `game.js` const THEME reads `window.NINO_THEMES[name]`, injects @font-face, builds asset paths. Switch with `?theme=<name>` (saved in localStorage). New style = copy folder, swap assets, edit theme.js, add one script tag in index.html. See `themes/README.md`.
Current theme: `engraver` ("The Old Engraver").

## Next
- Second theme to prove switching (needs new Muse quota/account, resets Dec 7).
- In-lobby theme picker UI (currently URL only).
- Weight bump option for word face at 61x38 phone size (only Cormorant 700 bundled).
- Per-theme colours via CSS variables from theme.js (colours are still in style.css).

## Decision 2026-12-05
- Primary theme: engraver. Relic family and the experimental style tests are paused and kept on disk, unlisted in the roadmap until Mohamed reopens them.

## Decision 2026-12-06 (card art)
- The card art follows the sheet he marked: red field 154,62,63 on both the word paper and the revealed faces; cream frame
  240,230,207; no dark line between frame and field; the symbol centred at ~0.61 of the card height. The theme tokens
  (`cbase.py`, `--rv-red` and friends) stay as they are - the sheet numbers are card art only.

## Decision 2026-12-06 (card art source)
- The card art is his own card image, not a redraw: the red field is cut from the TORCH card he sent, and blue / neutral /
  black are the same pixels recoloured to the theme's tokens. `card_i()` stays in the repo for the sheets, but the live
  cards no longer come from it.

## Decision 2026-12-06 (neutral card)
- The neutral card is the red card's design with a cream field: frame and field meet directly, no dark line on the frame,
  ornament and word dark. The revealed face carries no horizontal rules on any colour.
- The card word follows the H1 spec (Cormorant Garamond 700, tracking `.11em`, ink height 0.1278 of the card, centred,
  ink `#352b1a` on light and `#ffe7d9` on colour) - the card material stays his own image.

## Decision 2026-12-06 (neutral card field) - SUPERSEDED by the H1-tones block below
- The neutral card carries a darker field than the theme token (216,205,179 against the cream frame) and its specks,
  scratches and stains are painted dark, at the red card's density. The token stays as it is; this is card art only.

## Decision 2026-12-06 (neutral card = H1's tones)
- The neutral card sits on H1's own tones: field 232,220,192, frame 240,230,207, no dark specks, no inner line, no
  darkening. Frame and field share one grain and one mottle so the card reads as a single sheet; the only ornament is
  the two rules and their end dots in `#8a7048`. This replaces the darker-field decision above.

## Decision 2026-12-06 (the card's seam)
- The field meets the frame through a pressed crease, not a printed line: a 1px groove with a light ridge beside it.
  On light fields the groove is inside the field; on dark fields the fold is turned over so it still reads. Every
  colour and both faces (word and answer) carry it.

## Correction 2026-12-06 (crease scope) - SUPERSEDED at 08:25
- ~~The pressed crease is on the word cards only.~~ He reversed this at 08:25: the crease is on **both** roles, and
  the answer faces are built from the creased art. Kept here so the reversal is on record.

## Done 2026-12-06 08:35-08:50
- [x] row-4 pass on both roles (frame 12-15px, wave, pattern, retouch, seam) - numbers in DESIGN.md
- [x] silver symbol on all four colours
- [x] the two rules and their tip dots off the answer face, in the art and in the code (0px run on red/blue/black,
      11px = one dot on cream; word face keeps them at 334px)
- [x] parked experiments organised under `cardfx/experiments/` with a README row each
- [x] one value per fact across DESIGN / DECISIONS / ROADMAP (canvas 680x435, art red 154,62,63, frame 240,230,207)
- [x] pushed: 840e631 (row-4 pass) and 1c8bbc8 (experiments), plus this docs commit

## Row-4 match
- [x] frame 13-14px, outline wave at the sheet's amplitude and wavelength
- [x] hairlines +135%, specks shrunk to .65 radius at 1.5x peak
- [x] neutral card's marks no longer faint (dark_k 1.1, MOTTLE .55)
- [x] crease matched to the sheet's seam (ridge +15, dark line at .10/.35 of the field), on both roles
- [x] symbol neutral silver on all four colours, scale .96
- [x] the two rules + their end dots removed from the answer face only
- [ ] dots still softer/larger than the sheet's; corners still rounder
- [ ] groove on blue/black 20-40% lighter than the sheet's
- [x] answer face carries no rules and no tip dots (measured, 08:38)
- [ ] decide the word tracking (.11em vs .07em) - asked, no answer yet
- [ ] old red-field card family: delete? asked 05:27, no answer yet

- Open: real devices need a server that sends operatives a state without card colours (state is broadcast whole today).

## Retroactive log 2026-12-07 02:38-04:25 (written 04:40 from the commit history)
The build rule "every change gets a roadmap line with its commit" started at 04:28, so these nine commits went in
before it. This is the catch-up, taken from `git log` and each commit's own body.

- `902bae7` 02:38 - 48 engraved card symbols, assigned by card colour and fixed for the whole round: the assassin card
  takes one of the six black-card symbols, the seven neutrals take the seven quiet things, and red/blue take the shared
  24 tool/object symbols with no repeat inside a game. New Muse engraving set keyed off chroma green, processed by
  `cardfx/mk_syms_ui.py` (build_clean -> colorize -> paper_sym) into `themes/engraver/cards/sym-*.webp`. Assignment
  moved into `makeGame`; `theme.js` gains `neutral_symbols`.
- `166b134` 02:43 - the two rules of a word card spanned the inner frame (3.5..96.5) with a dot at each end, in the
  frame's own ink, on normal / spy / endword cards. **Superseded 04:35 by `bab7bbd`**: the span now follows the word.
- `9acf7fa` 02:44 - the neutral card art carried the rules baked into the paper (`mkneutral_plain.py`), so they showed
  through on every cream card. The generator now fills those rows from the paper around them; row deviation at the old
  rule rows went from 51-82 levels to nothing. The rules live only in the word card's SVG.
- `846455a` 03:01 - the electronic Mixkit sound set replaced with paper and dry wood (page turns, paper slides,
  crumples, wooden knocks). All 19 events wired, including the five that had no sound. Every file levelled on one
  scale (mean -22 dB plus its event gain, peak limited); the saved mute still gates every play.
- `df7d82a` 03:08 - the winner announcement Shafei approved (red, blue, and the assassins) replaces the brass sting.
  The three lines sit ~6 dB above the rest of the set (mean -14.9 dB, peak -2.4); the saved mute still gates them.
- `562a665` 03:12 - there is no assassin team: the black card means the other side wins. The win voice always names
  `s.winner`, the same value the winner overlay shows, and `win-assassin.mp3` is gone. `test_round.py` now records every
  played sfx and checks the voice and the overlay name the same side.
- `f266122` 04:09 - parchment styling for the clue panel, timer pill, winner card and copy log (`ui-v2/ui.css`, +43
  lines) and the screen-capture script `shots_screens.py` (+159).
- `e600af2` 04:20 - the two rules and their tip dots drawn on every unrevealed board card, scaled to the small card
  size, and hidden on reveal (`.card .wordframe`, `.card.revealed .wordframe` in `style.css`).
- `7d2fe19` 04:25 - `shots_screens.py`: the mobile page joins the same browser context (BroadcastChannel does not cross
  contexts), plus element crops for the score bar and the sound toggle.

## Word-card rules 2026-12-07 (FINAL, decided 04:36)
He rejected the first two attempts and sent his own reference card (`image-39802cb9.jpg`, card 787px wide, four cards:
BAKER, SAXOPHONE, TORCH, أسطرلاب). The final geometry was measured off that image's pixels and is now the reference:

- **The line is ONE fixed length on every card** - short word or long, never taken from the word's width. 50.06% of the
  card width (394px of 787), centred. BAKER, SAXOPHONE, TORCH and أسطرلاب all carry the identical line in his image.
- **The end dot is detached from the line** by a small gap: dot centre 2.86% of the card width outside the line end
  (22.5px), dot radius 0.57% (4.5px), so the gap between the line end and the dot's edge is 2.29% (18px). Round dot,
  square line end.
- **The line is a light hairline**: stroke 0.26% of the card width (~2px), in the frame-edge ink `#b9a984` (already the
  `.wrule` colour) - not the heavier 1.05/1.9px it had.
- **Fixed heights**: the two lines sit at 0.332 and 0.661 of the card height (21.25 and 42.30 of the 100x64 viewBox), the
  word optically centred between them, so the two lines stay symmetrical on every card.
- Everything is expressed as a fraction of the card width and height, so the board card and the big card are the same
  shape at different scales - only the scale changes. The only floors are 0.5px stroke and 0.9px dot radius, which stop
  a sub-pixel stroke vanishing on the small card.
- Code: `layoutRules(card)` in `ui-v2/game.js`, called from `fitWord` (board card), from the big card, and from
  `ensureUnder` (the face under the peek lift, with a `requestAnimationFrame` re-run after the clone lays out).
  `wordFaceSvg` keeps placeholder rules that `layoutRules` replaces on the first fit.
- Commit: `1442af8` (game.js) + the roadmap line. Checks: `test_round.py` FULL ROUND PASSED, `test_game_v3.py`
  CYCLE / ASSASSIN+AR / ASSETS PASSED. Captures at dsf 4 via `rulecheck3.py`: `_rule-short.png` (برج),
  `_rule-long.png` (حمار وحشي), `_rule-vs-ref.png` (his card above ours, short and long).

### Superseded history (kept so the reversals are on record)
- `166b134` 02:43 - the rules ran the full inner frame (3.5..96.5) with the dot ON each line end.
- `bab7bbd` 04:35 - the rules were sized to the word (word + 8.5% each side) with the dot flush on the line end. He
  rejected it: the dot must be **detached**, and the length must be **fixed**, not word-relative.

## Rules for changing this build (from Mohamed, 2026-12-07)
- **Read `ROADMAP.md` in full before any change.** What is agreed and pushed here is the reference; the agent's own
  reading of the moment is not. No working from memory of what it thought it decided.
- **Anything agreed and pushed is not changed again on the agent's own initiative.** A change happens only when Mohamed
  asks for it by name.
- Every finished piece is committed and pushed at once, one commit per change with a clear message, and its hash is
  reported. Every change gets a line in this file (date + what changed + the commit), written with the commit.

## QA sweep 2026-12-07 04:42-04:48 (reported, nothing fixed)
Scripts `qa_modes.py`, `qa_flow.py`, `qa_probe.py`, `qa_probe2.py` (commit `ab1b8c5`), shots in
`/downloads/muse-etch/qa/`. Modes run: 2 players (one team / one per team), 3, 4, 6, 8; Arabic and English word
packs; hidden card, revealed card, the peek lift; the assassin card; alternating teams; phone viewport 390x844;
plus the clock, a mid-game leave and closing the host tab.

What passed: 25 cards dealt (1 assassin, 7 neutral, 8/9 per team) in both packs; the unrevealed card shows the word
with the two rules and no symbol; the revealed card shows the symbol and drops the rules; the peek lift works; the
assassin ends the round and the other team wins with its symbol loaded (`sym-assassin-vial.webp`); the clock passes
the turn; a mid-game leave removes the player and the board keeps running; closing the host tab hands over to another
tab; no console errors and no 4xx anywhere.

Open findings, in the order he should fix them:
1. 6 and 8 players cannot play: the lobby has exactly four seats (one spymaster + one operative per team). Extra
   players are labelled "spectator", see the board and cannot flip a card. Real 6/8-player games need more seats -
   a game change, not a network one.
2. Phone board is small: cards 68-78px wide with ~280px of empty space under the board on a 390x844 screen; the
   words are near the limit of legibility. The board should grow to the screen.
3. The start button stays enabled-looking while a team is incomplete; the only feedback is a 3-second toast
   ("each team needs a spymaster and an operative").
4. The clue strip is an empty parchment bar before the first clue.
5. The chrome is Arabic only (`UI_LANG = "ar"` in game.js): the language chip changes the word list, not the UI.
6. Docs: the "Needs review" note about missing assassin symbols is stale - all six `sym-assassin-*.webp` exist
   (37 symbol files in `themes/engraver/cards/`) and the assassin test passes.

## Online rooms 2026-12-07 04:49-05:03 (branch `online-rooms`, NOT merged, NOT deployed)
Shafei's spec: star topology with an authoritative host, TURN-ready ICE, 8 in the room with four playing seats,
no host migration, private roles and cards never in a public broadcast, token reconnection (never by name), and the
host's clock as the only clock.

What was built (commit `580c836`, plus `84bfe36` for the vendored library):
- `ui-v2/net.js` - the transport. `local` (the original BroadcastChannel, still the default, unchanged behaviour) and
  `p2p` (PeerJS). Host peer id is `ninocod-<room code>`; every player connects only to the host; clients never talk to
  each other. `?net=p2p` selects it.
- `ui-v2/game.js` - `stateFor(player)` builds each player's snapshot: the spymaster sees the whole board, an operative
  or spectator only gets the colour and symbol of already revealed cards, and the finished board is public again.
  `hostApply` gained `ready`; start is refused online while a seated player is not ready (local mode keeps the old
  rules). `hostHello`/`hostJoined`/`netPeer` handle tokens, connection state and the welcome message. The host's
  `hostNow` rides on every snapshot and `renderTimer` measures the remaining time on the host's clock (`hostSkew`).
  A 2.5s host beat plus a 9s silence test ends the room when the host goes. Host election is local-only now.
- `ui-v2/index.html`, `ui-v2/style.css` - ready toggle, invite-link button, per-player ready/offline chips.
- `ui-v2/vendor/peerjs.min.js` (1.5.4, hash in `vendor/README.md`).
- `test_online.py` + the two probes: 29 checks over real WebRTC.

Test results (all passing, `test_online.py`): two separate browser contexts meet in one room; four seats fill; ready
gates the start; an operative's snapshot carries 25 nulls where the colours would be, no `data-color` in the DOM and
no symbols; a clue and a guess travel; the revealed colour becomes public; a reload keeps the same player id, the same
role and the same private state; a forged sender id is refused; eight players fit and the ninth is refused with a
message; a wrong code says "no room with that code"; closing the host tells every guest. ICE on this machine: direct
host-to-host UDP, 2ms RTT. Local mode regression: `test_round.py` FULL ROUND PASSED, `test_game_v3.py` CYCLE /
ASSASSIN+AR / ASSETS PASSED.

Known limitations:
- Every peer in the test is a separate browser context on one machine and one network. Cross-device and
  cross-network play (phones on mobile data) is untested here.
- WebRTC needs a secure context: https or localhost. Serving the folder over plain http from a laptop's LAN address
  will not open a data channel, so phones need an https host - not decided yet. GitHub Pages was asked for on
  2026-12-07 05:16 and is blocked: the repository is private and GitHub only serves Pages for a public repository or
  a paid plan (Settings -> Pages says "Upgrade or make this repository public to enable Pages"). Nothing published;
  waiting on Mohamed: make the repo public, or another free static host, or localhost only for now.
- No TURN configured, so a symmetric-NAT or strict-firewall network will fail to connect. `window.NINO_ICE` is the
  hook for a TURN relay when testing shows it is needed.
- No host migration: the host leaving ends the room (his decision).
- A player who drops mid-game keeps their seat and private state, but if it is their turn and the timer is off the
  game waits for them.

## Spymaster secrecy 2026-12-07 05:16 (branch `online-rooms`)

Mohamed: a team's spymaster must not see the other team's cards at all - not hidden in the interface, but never sent
to him. What he sees: his own team's colours, the neutral cards, the black card. The other team's unrevealed cards
reach him as nothing (they draw as plain word cards, identical to a word card before the reveal).

- `stateFor(playerId)` sends a spymaster the colour of every card except the other team's unrevealed ones, which are
  `null`. Operatives and spectators are unchanged (revealed cards only). A finished board is still public so the
  end-of-round colours read for everyone.
- The host draws from the same snapshot its players get (`render()` split into `render()` + `renderBody()`, the host
  calls `stateFor(ownId)`), so the screen never shows more than the player at the keyboard may know.
- `window.ninocod.view` exposes the host's own redacted snapshot for the test.
- `test_online.py`: 32 checks, 0 failed (red spymaster's snapshot: 9 red, 0 blue, 7 neutral, 1 assassin, 8 null).
- Neutrals are still sent, but a neutral card and an unrevealed word card are the same cream card in this design, so
  on screen the spymaster reads: my colour, the black card, everything else plain. Making neutrals look different is
  a card-design change, not done without his word.

Commit `0a13b00`.

## Reveal at the answer 2026-12-07 05:27 (branch `online-rooms`)

Mohamed: when a guess is right, that card shows its colour to both teams there and then - the reveal is per card at
the moment of the answer, not only when the round ends.

Checked against the code and covered by test: the host sets `revealed[i]` on every guess, `stateFor()` hands that
one card's colour to every player including both spymasters (the rest of a spymaster's board stays redacted), and the
card flips to its coloured answer face at once. Four checks added to `test_online.py` (36 checks, 0 failed):
- the reveal happens at the guess, not at the end of the round (`phase` is still `game` on both spymasters);
- the other team's spymaster gets that card's colour (`red`);
- he still gets nothing for the cards that were not guessed (`{red:1, blue:8, None:8}`);
- the card is drawn with `revealed` + its colour class on his board.
No face, geometry or card design touched (his point 5).

## Deployed 2026-12-07 05:33 (GitHub Pages, branch `online-rooms`)

Mohamed's decision: the repository goes public and Pages serves `online-rooms`; `main` stays `8cac349` until he
reviews and merges.

- `Shafei012/ninocod-v3` changed from private to public (Settings -> General -> Danger Zone -> Change visibility).
- Pages: Deploy from a branch, branch `online-rooms`, folder `/ (root)`; no Jekyll theme, no build step, the folder is
  served as it is. First deployment run 47742840698, status deployed.
- Site: https://shafei012.github.io/ninocod-v3/ui-v2/ - the game lives in `ui-v2/`, so the repository root URL has no
  index.html and 404s by design. Use the `ui-v2/` URL.
- Verified in a browser over https: `isSecureContext` true, `Peer` and `RTCPeerConnection` present, a room was created
  (code D4GB) and the lobby rendered. Screenshot `/downloads/cloud-browser-20261207-033358.png`.
- Every push to `online-rooms` now republishes the site automatically.
- Copy fix (158cc8d, Mohamed 05:34): the Arabic string block had no `seat_empty` key, so the lobby fell back to English
  "empty seat". Added `seat_empty:"مقعد فاضي"`; all four seats now read it, nothing else in the ar block was missing
  (80 keys in en, 79 in ar, that one was the gap).

## Pending: real phone test 2026-12-08

Mohamed tests the online build on a real phone from his PC tomorrow (2026-12-08). Needs the page served over https
(WebRTC refuses plain http off localhost) - the GitHub Pages URL covers it. Not done yet; result to be recorded here.

## The seven decisions, checked 2026-12-07 05:52 (branch `online-rooms`)

Shafei asked for a line-by-line answer with the test that proves each one. Commits `58c2fd5` and `bc85027`;
`test_online.py` is now 44 checks, 0 failed; `test_round.py` and `test_game_v3.py` still pass.

1. Star, authoritative host, every command checked. Evidence: "star: a guest holds one peer connection, the host
   holds one per guest" (1 vs 3); "the guess is applied by the host"; "a forged sender id is refused". Gap found and
   FIXED in `58c2fd5`: `start`, `timer`, `custom` and `newGame` had no sender check, so a guest could start the game,
   change the clock or the word list with a crafted message. They are now accepted from the host's own tab only, and
   "a guest cannot start the game" / "a guest cannot change the timer" cover it. Still open: signalling runs on the
   public PeerJS cloud broker (no game data passes through it, but the handshake depends on that free service).
2. STUN and direct WebRTC, TURN built into the architecture. Evidence: "peers pick an ICE candidate pair"
   (host/host UDP, rtt 0.002), "the path is direct or relayed, never nothing"; peerjs 1.5.4 is vendored in
   `ui-v2/vendor/`, not loaded from a CDN. Gap: `window.NINO_ICE` is the hook and nothing is configured behind it - no
   TURN server is provisioned or tested, so a symmetric-NAT pair will fail to connect.
3. Lobby, 8 including the host, names, connection state, ready, host-only start. Evidence: "eight players fit in one
   room", "the ninth is refused", "the ninth sees a message", "ready reaches the host", "host start is refused until
   everyone is ready", "a guest cannot start the game". Gap: the offline badge is rendered from `connected` in every
   snapshot but no check asserts the badge itself.
4. Host leaves: room closes, everyone told, no migration. Evidence: "guests are told when the host goes". Host
   election exists in local mode only (tabs in one browser); the p2p path returns before it.
5. Secrecy. Evidence: "operative snapshot hides every unrevealed colour", "operative snapshot hides the symbols of
   hidden cards", "spectator-style snapshot cannot see the assassin", "a spymaster sees his own colour, the neutrals
   and the assassin", "the other team's cards reach the red spymaster as nothing at all", "the same the other way
   round for the blue spymaster", "the other team's spymaster sees the guessed card in its colour", "still does not
   see the cards that were not guessed". Private state goes per player through `chan.sendTo(id, ...)`. Two honest
   notes: roles are public in every snapshot (that is how seats render; the cards are what is hidden), and local mode
   has no private channel at all - secrecy is a p2p property.
6. Reconnection by token, not by name. Evidence: "a reload keeps the same identity", "a reload keeps the same role",
   "the reconnected player still sees the revealed card", "reconnecting is a token, not the name: the same name gets a
   different identity", "the same name does not inherit the old seat or role". `bc85027` moved the id and the token
   from `Math.random().toString(36)` to `crypto.getRandomValues` (8 and 16 characters); still stored per room code in
   localStorage.
7. Timer on the host's clock. Evidence: "one deadline, set by the host, in every player's snapshot" (the same
   millisecond on host and guest), "clocks agree across devices" (89 vs 90), "the timer is running in this round";
   `hostTick` moves the turn on when the host's deadline passes and each state message carries `hostNow` for skew.
   Gap: a guest whose system clock jumps is corrected by the skew sample but that path is untested.

Test fix in the same commit: the two spymaster checks after a guess read `window.ninocod.view` (the host's redacted
snapshot) instead of `.state`, which is the raw board on the host - with the blue team starting they had been reading
the raw board and would have passed a redaction bug.

## Reveal animation 2026-12-07
His reference video plus the follow-up: the card must not swap faces suddenly.
- `@keyframes card-reveal` (style.css): the card turns over on its vertical axis, rotateY 0 -> 180 by 40% of the
  timeline, so the word face leaves and the symbol face arrives at the halfway point; then it lifts out of its cell
  (translate -104% of its own height, -5% x, -8deg, scale 1.05) at 64-78%, overshoots 2.5% at 90% and settles. 1000ms,
  cubic-bezier(.35,.08,.22,1). One animation drives the whole sequence, so no step can cut another short.
- `card-lift-shadow` on the revealed symbol wrap: no shadow while the card is still in its cell, a wide soft shadow
  while it hangs and settles.
- The assassin shake now starts at 520ms, after the flip, so it cannot be mistaken for the flip.
- `prefers-reduced-motion: reduce`: the reveal animation, the lift shadow, the assassin shake and the flip transition are
  all off; the card is simply turned over and already in place.
- `game.js`: `POP_MS = 1000` plus a `popping` map, so the `pop` class survives a p2p re-render for the whole motion. It
  used to be dropped mid-animation when the board re-rendered.
- Nothing else changed: faces, colours, stroke, paper and the neutral card are untouched. The red field stays 154,62,63
  per the 2026-12-06 card-art decision; the reference mock's red is deeper (#7a1f26), and that was NOT applied because
  it would contradict the sheet he marked. Blue (#345170 vs 33506e), black and cream already match the reference, and
  every revealed card already carries the symbol shadow.
- Proof: p2p clip `/downloads/rev/reveal-p2p.mp4` (10s), four revealed faces `/downloads/rev/ourfaces.png`.
- Verified: `test_round.py` FULL ROUND PASSED; `test_game_v3.py` CYCLE, ASSASSIN+AR and ASSETS PASSED; the reveal and
  reduced-motion checks pass. `test_online.py` was not re-run after the flip (style-only change; it was 44 checks, 0
  failed on cb975f7).
- Sits on top of cb975f7.

## Reveal animation, 2nd pass 2026-12-07 (measured from his reference video)
He rejected the no-flip version and sent a second reference video; the flip stays, and the motion is now measured
from that video (30fps, 459 frames, /downloads/video-6345dc9d.mp4) instead of estimated.
- Measured on frames 77-175 of one cycle: the card turns over in its cell (0.2s), then rises 0.92 of its own height,
  moves 4.6% of its width to the right, tilts -5.8deg, and the card size does NOT change (second-moment extents
  107.8 -> 108.2px, i.e. +0.4%). It hangs, then drops back 3.6% past its cell and settles. The rise decelerates hard
  (first frame ~-22px, last frames ~-2px), so it is an ease-out, not linear.
- `@keyframes card-reveal` now carries those numbers with a 1000ms budget: flip 0-30%, rise 30-62%, hang 62-74%,
  fall with overshoot 74-90%, settle to 100%. `translateZ(28px)` at the top of the arc adds the perspective pop he
  asked for (the card is inside `perspective:700px`), which reads as roughly +4% without changing the card's size.
- The word card stays visible under the flying card: `ensureUnder()` now runs when a card is first revealed, and
  `.card.pop .card-under` shows the cloned word face for the length of the flight. It hides again when the card lands.
- BUG fixed (this is why the earlier clips only ever showed the flip): `render()` rebuilt `className` on every state
  update, which dropped `pop` and restarted the animation from 0, so the card flipped and snapped back into its cell.
  The class is now kept while the pop window is open, and the flight is driven by an inline animation on the card's
  inner element so a render cannot cut it.
- No rim light while flying (his correction): the light on the card edges is the existing gold glow of the pending
  card, before the answer; in flight the card carries a shadow only.
- Searched first, as asked: no earlier implementation of this effect exists in the repo or its history. `rg` over
  ui-v2 finds only `card-reveal`/`card-lift-shadow` (mine), `assassin-shake`, `sym-in`, `tag-drop`, `field-in`,
  `dealin`, `flash-fade`; `git log --all -S` finds `rim-light` and `popout` nowhere, and the closest existing pieces
  are `.card{perspective:700px}` and the `[data-peek]` "peel up" lift that the word-under clone comes from.
- Proof: `/downloads/rev/reveal-p2p.mp4` (p2p, full sequence) and `/downloads/rev/compare.mp4` (reference on top,
  ours below, same duration).
- Verified: `test_round.py` FULL ROUND PASSED, `test_game_v3.py` CYCLE + ASSASSIN+AR + ASSETS PASSED.
- Sits on top of c54995d.

## Card structure + reveal, 3rd pass 2026-12-07 (elements, commit 836db56)
His decision: take the card structure from the 5 December build and use it now, and that structure becomes the
reference for all card work from here. The flat composite face images are retired.
- REFERENCE: `/downloads/ninocod-dec5-view/ninocod-v3/ui-v2/game.js` line 326 (`symbolFace`) is the card-structure
  reference: `wavyRect` torn outer + cream frame + edge line, `SYM_FIELD` colour, grain, crease lines, specks,
  vignette inside a clip path, and the symbol as its own element. `face-*.webp` (the whole answer face as one image)
  is RETIRED and must not be used again.
- `symbolFace()` rebuilt to that recipe with the current geometry (amp .33/.19, inner 3.5/3.45/93.0/57.1, frame 13px),
  plus `grainDefs()`, `grainLayer()` and `creaseLines()` restored from the 5 Dec file. The answer card is now four
  layers inside its own DOM element: paper outline + frame (SVG), field colour + grain + creases + vignette, edge
  line, and `<img class="symink">` for the symbol.
- The flip is on the answer face itself: `.card.revealed .card-inner{transform:none}`, `.face.back` rotates 180->0
  and then carries the flight; `.card.revealed .face.back` has z-index 2 and a soft drop shadow.
- The word card under it is never cloned, dimmed or transformed: `ensureUnder()` and `.card.pop .card-under` are gone.
  It stays its own element at full size, which is what fixes the stretched card under the flying one.
- The symbol is its own animated element (`sym-settle` on `.symink`), so it can move and scale without the card.
- `card-lift-shadow` is a large soft silhouette shadow (-3px 5px 6px -> -16px 24px 28px) down and to the left; no rim
  light in flight, per his correction.
- Motion numbers unchanged from the 2nd pass (measured, not estimated): rise 1.04 card heights, 4.6% right,
  -4.5deg, size constant, ease-out, hang, 3.6% overshoot, settle, 1000ms.
- All three suites pass on this commit: test_online.py 44 checks 0 failed, test_round.py FULL ROUND PASSED,
  test_game_v3.py CYCLE + ASSASSIN+AR + ASSETS PASSED.

## Card colour + symbol motion 2026-12-07 (commit 75f229a)
He measured the revealed red as 119,28,38 on screen against the approved 154,62,63, and said the symbol still only moved
with the card.
- COLOUR: the 5 Dec element recipe with the original theme fields renders red 124,28,38 in Chrome. The approved
  154,62,63 comes from the Python pipeline that baked `face-*.webp`: its lighting filter (`feDiffuseLighting`) is
  applied by that renderer differently from Chrome, so the same numbers do not land on the same pixels. The layer
  recipe is untouched; only the three field colour inputs in `themes/engraver/theme.js` are compensated, and the
  result is measured off the final capture, not calculated:
  red `#9a3e3f` -> 154,62,63 (target 154,62,63); blue `#375677` -> 52,81,112 (target 52,81,112);
  black `#141316` -> 20,19,22 (target 20,19,22).
- SYMBOL: the animation was declared and then cancelled - a later rule
  `.card.pop .face.back .symink,.card.pop .face.back .symframe{animation:none}` stopped both, so the symbol only
  travelled with the card. That rule now stops the frame only. `sym-settle` is a visible pop of the symbol on its own:
  scale .5 -> 1.18 -> .97 -> 1.04 -> 1 with a small rise, 0-22% hidden while the card is still turning.
- Measurement tooling: `qa_field.py` clones the live `.symwrap` into a fixed row of red/blue/assassin cards for a fast
  colour read; `qa_rev3.py` captures the real reveal at 3x for the pixel measurement.

## PAUSED 2026-12-07 at 75f229a / 139bb8d (his call: "we will continue another time, there are errors")
State at the pause: `online-rooms` = 139bb8d (ROADMAP) on 75f229a (card face colour matched to the approved art on
screen + symbol animation unblocked). `main` untouched at 8cac349, nothing merged. All three suites pass on 75f229a:
test_online 44/0, test_round FULL ROUND PASSED, test_game_v3 CYCLE/ASSASSIN+AR/ASSETS PASSED.
Colours stay as they are now (matched on screen); no return to the 5 Dec raw values - his instruction.
Still open when he comes back:
- the flying card's shadow is lighter and tighter than his reference, which has a bigger, softer shadow down-left;
- our tilt is -4.5deg, the reference measures -5.4deg;
- the reference hangs about 2.3s at the top, ours settles after 1000ms (that hang is the game's own beat, not the flight);
- the black/assassin field colour was measured on a calibration row, not on a real revealed assassin card;
- the symbol at its peak scale (1.18) may spill past the field edge, needs a look at real card size;
- the reveal has not been checked at phone width.

## Card faces flattened to his reference mocks 2026-12-07 (commit 285199f)
He sent two reference mocks and the rule "whatever is in the build and not in the mock is removed, not softened".
- ANSWER FACE (`symbolFace`): grain, vignette, crease lines and specks are gone. What is left is exactly what the mock
  shows: torn paper outline, cream frame, dark seam, flat field, symbol. Frame 3.37-3.46% of the card width (mock
  3.38%), seam 0.53 units, frame shadow toned to opacity .22. No drop shadow around a resting card (the mock has none);
  the flight shadow is unchanged.
- FIELD COLOURS back to the theme's own values - that is what the mock measures: red #7b1f27 -> 123,31,39 (mock
  122,31,38), blue #34506f -> 52,80,111 (51,80,110), black #141416 -> 20,20,22 (20,20,22), cream #e8dcc0 ->
  232,220,192 (231,220,192). Field std now 1.1-2.8, mock 1.7-2.6: the field is flat.
- WORD FACE: `CARD_GRAIN` is 0 in the theme (grain off) and the specks/creases are cut to what the word-card mock
  shows - 6 dots at .09-.21 opacity, one hairline crease at .09 (was 9 dots at .16-.42 and 2 creases at .14).
- Measured word card against the mock: paper 232,221,193 (mock 238,223,190 - a JPEG-level difference), rules at
  32.4-33.6% and 66.0-67.0% of the card height (mock 33.8-34.5% and 65.5-66.2%), red word card 154,62,63 (mock
  154,62,63 exactly).
- Open on the word card: the mock shows a revealed card carrying its WORD on a red field; our revealed card carries the
  symbol and the word lives on the cream face. That is a game-design difference, not styling - not changed.

## Six measured gaps closed 2026-12-07 (commit b719dfb)
His rule: differences from the reference are not a choice - they get matched.
1. Word paper: the face stopped painting `card-neutral.webp`; it uses the theme field `#eedfbe` = 238,223,190 (mock 238,223,190).
2. Rules moved to 34.15% and 65.85% of the card height (mock 33.8-34.5 / 65.5-66.2); stroke 0.34% of the card width so the drawn line lands on the mock's ~0.49% once anti-aliasing is counted.
3. Resting card shadow: the frame shadow is down to .06 opacity - the mock has almost none.
4. The hand-placed rotation (`.card:nth-child(5n)… rotate`) is removed, so the rules sit level; measured slope now 0.01% of the width.
5. The specks are gone; the paper carries faint grain only (.06 dark / .04 light), which is what the mock shows.
6. Frame thickness re-checked after the change.
Live proof (GitHub Pages, commit b719dfb): `/downloads/rev/live/1_operatives_words.png`, `2_revealed_symbols.png`,
`3_spymaster_colours.png` - states 2 and 3 are the same board.
Still not matching the mock: our paper is perfectly flat (the mock has faint stains and a crease), our torn edge is
softer than the mock's, and on the coloured spymaster cards the rules stay `#b9a984` where the mock's red card shows a
light rule on the dark field.
Structural difference, not styling: the mock's revealed card carries its WORD on the coloured field; our revealed card
carries the SYMBOL and the word stays on the cream card underneath.

## Symbol card on the approved word frame, SYM-1 silver 2026-12-07
- The symbol face now uses the word card's frame: the traced K2 inner path scaled 0.963 about the card centre, no dark
  line on the field boundary (commit 2d325d9). Mohamed: one frame for both faces, the word card's.
- Symbols are neutral engraved silver (SYM-1): `grayscale(1) brightness(1.15) contrast(1.12)` plus a shadow cast below,
  instead of the warm sepia ink. The cream card gets a slightly stronger contrast so the silver still separates.
- His own symbol files are used for the card faces: `themes/engraver/symbols/watch.webp`, `key.webp`, `raven.webp`,
  `hourglass.webp` (the reference's four objects), not a substitute from the ink set.
- Word centring is now per script: the ink must sit exactly between the two rules. The rules' midpoint is 49.75% of the
  card height; measured from the rendered card the ink sat above it, so Latin targets 50.55% and Arabic 49.47%. These
  two constants are NOT yet verified to the +/-0.3% Mohamed asked for: on a board card one pixel is 0.93% of the card
  height, so a 3x capture is needed to measure it (the 3x harness attempt produced mis-cropped frames).
- `qa_grid.py` builds the whole set in one run: word cards, the spy's word-on-colour card, four symbol cards from the
  app's own `symbolFace` with his symbol files, and a blank card (word and rules removed AFTER the last fit, because
  fitWord re-creates them).

## K2 word card - word, rules and frame measured against his mock 2026-12-07 (commit 2d325d9)
- Word ink now matches the mock per word: BAKER 9.36% vs 9.36%, TORCH 9.57% vs 9.57%, Arabic 14.47% vs 14.68% (all
  percentages of the card width, measured off his image-d131cee0.jpg at its own 490px card size).
- Ink centre: 50.48 / 49.91 / 52.45% against his 50.46 / 49.94 / 52.39%. The Arabic word sits lower by 2.69% of the
  card height, as his mock does.
- A long word shrinks until it fits inside the card (86% of the width), it is never clipped: SAXOPHONE lands at 8.72%
  ink against his 9.36% because our tracking makes it wider than his (75.7% of the card width against 72.3%).
- Rules: stroke 0.30% of the card width with no 1px floor - the hard 1px line read darker and thicker than his soft
  1-2px rule at 490px. Positions stay at the measured 33.70 / 65.80% of the height.
- The word face lost the dark hairline on its field boundary and its cream band is wider: the field is the traced K2
  inner path scaled 0.963 about the card centre, which matches the ~4.5% rim measured on his word card against the
  2.66% traced for K2. The blank symbol face keeps the K2 hairline until Mohamed decides whether the two faces should
  share one frame.
- Capture: a local static server (`QA_BASE=http://127.0.0.1:8130/?net=p2p`) is used for measurement runs, because a
  pushed commit can take minutes to appear on Pages; the board shot in the same run is taken only after every card's
  visibility is restored, and all 25 cards are then checked - each field must sample as the cream colour.

## No texture for now 2026-12-07
- Mohamed (74897387): texture is the last step, after every card (words + symbols) is finished and approved. Nothing
  textured goes in until then, and the card stays clean like K2.
- The cream paper image that covered the word card's field is switched off, so the field is the flat measured colour
  231,220,192; the default field colour moved from #f2e2c4 (242,226,196) to #e7dcc0 to match it.

## K2 word card - rules made visible, positions re-measured 2026-12-07
- Re-measured his mock image-d131cee0.jpg at its own card size (490px): the two rules sit at 33.6-33.8% and
  65.65-65.98% of the card height (the code had 34.15 / 65.85), so they moved to 33.70 / 65.80%.
- Rule stroke now has a 1px floor. On the board card (170px wide) 0.34% of the width is 0.58px, which the browser
  antialiases into a barely visible line; his reference card is 490px wide and shows the same proportion clearly.
- Rule colour re-measured on the mock: 185,168,135 on paper 234,217,184 - which is the #b9a984 already in the build,
  so the colour does not change.
- Word ink re-measured at four thresholds: 9.16-9.63% of the card width for the Latin words and 14.5-14.9% for the
  Arabic one, stable across thresholds 60-140. The 7.4-7.7% figure used earlier came from a clipped crop and was too
  small; the build targets 9.4% Latin / 14.6% Arabic.

## Screenshot capture: the white frames were the capture path, not the site 2026-12-07
- Every Playwright screenshot of the game screen came back pure white (mean 255) while the landing page captured fine.
  The board was painting the whole time: the compositor surface was not being captured in this environment.
- Capture the game screen through CDP `Page.captureScreenshot` with `fromSurface:false` instead of
  `page.screenshot()`; that returns the real frame. `qa_live_board.py` takes a plain, uninjected board shot this way.
- The harness also needed: `--disable-dev-shm-usage` (a 12000px page screenshot otherwise fails), element screenshots
  instead of viewport clips, and the page background forced dark, since html/body carry no background colour of their
  own in the game view.
- A word-fitting error can no longer stop the board: `fitAllWords` and `layoutRules` are wrapped, and a `getBBox`
  failure returns a zero metric instead of throwing.

## K2 word card - sizes taken from his mock at its own card size 2026-12-07
- Re-measured his word-card mock image-d131cee0.jpg at the card's own width (490px): Latin word ink is 9.18 / 9.41 /
  9.65% of the card width (BAKER / SAXOPHONE / TORCH) and the Arabic word is 14.72%. The earlier 7.4-7.7% figure came
  from a different crop and was too small - the rendered words looked smaller than his card, which is what it was.
- Latin words are now sized to a 9.4% ink target and the Arabic word to its own width factor (0.126 of the card
  width); the word is clamped to 78% of the card width, since his longest word reaches 72.4%.
- Vertical centring for Latin uses the cap height from the baseline instead of the em box, so the ink centre lands on
  the rules' midpoint (his mock: 49.97-50.44% of the card height; Arabic 52.50%, so Arabic keeps the em-box centring).
- The cap ratio 0.624 comes from the paint: canvas measureText and SVG getBBox both report the em box for this font,
  which is what had been shrinking the word to ~62% of the target.
- `qa_words_k2.py` now also writes `wt.__node`/`wt.__txt`, which the page uses to know a word changed; without them
  `fitWord` returned early and every card kept its page-load size. Capture moved to dsf 4 (a 12000px page screenshot
  failed in Chromium).

## K2 word card - the card actually paints, and the word is measured for real 2026-12-07
- The board card had no silhouette: `style.css` carried `.card .wordframe > :not(.wrule):not(.wdot){display:none}`,
  which hid the frame path, the field path and the paper image. Removed (5fc4025). Every screenshot before this was
  showing a bare word on the dark page, not a card.
- Before that, `dcc7376` gave each face render a unique clipPath/filter id: the board draws a face more than once and
  Chrome resolved a detached clipPath, so the paper image escaped the clip and the card became a cream rectangle.
  `e3517ac` made `.card .face.front` background transparent, so the drawn frame and field are the only card.
- Root cause of the word being too small: `fitWord` measured the ink with canvas `measureText` on the first family in
  the computed font list, and that measurement fell back to another font - it reported ~1.03em of ink instead of the
  0.625em the card really paints. The size feedback then shrank every Latin word to ~62% of the target, which is why
  moving the target 0.0865 -> 0.1014 changed nothing on screen.
- Fixed by measuring the ink the way the browser paints it: a hidden SVG `<text>` on the same font stack, `getBBox()`
  for height/ascent/descent. The target is now the rendered ink itself, set to the middle of his mock's band
  (image-d131cee0.jpg: 7.4-7.7% of the card width) instead of a fudged 0.1014. Vertical centring uses the same real
  ascent/descent. The dead canvas helpers are gone.
- `qa_words_k2.py` was also lying: it replaced `.word`'s textContent, which deletes the inner `.wt` span, so `fitWord`
  returned early and the card kept a default font-size. It now writes into `.wt` and lets the page fit the word.

## K2 word card 2026-12-07
- Word ink height set from his mock image-d131cee0.jpg: 7.4-7.7% of the card width. The fit target moved 0.0865 ->
  0.1014 because the old value rendered 6.33% on screen.
- The rules and dots keep the geometry already measured off the same mock (34.15% / 65.85% of the height, line
  50.06% of the width, dot 0.57% radius, gap 2.86%).

## K2 approved - everything else removed 2026-12-07
- Mohamed approved K2 as the only card shape ("احفظ شكل الكروت دي عندك، بخلافهم احذف أي حاجة تانية").
- Removed from the build: `wavyRect` (the generated edge, no longer called), the unused `SYM_EDGE` colour, the 24
  retired `face-*.webp` composites, `ui-v2/qa_faces.html` (the old composite-face test page) and the 6-row colour
  grid harness `qa_blank.py`.
- Registry marks K2 APPROVED and K1 removed.

## K2 - thin dark line on the field boundary 2026-12-07
- Every card gets a hairline on the inner field path: stroke #25221b, width 0.18% of the card width, on all four
  colours and on both faces. His cream card needed it: the field (231,220,192) sits too close to the cream frame to
  read as a card without it. Field colours are unchanged.
- The colour is the darkest warm tone measured on his word-card mock image-d131cee0.jpg, where the card edge reads
  37,34,27.

## K2 - card outline traced from his own zoom 2026-12-07
- The card outline and the field outline are no longer generated: they are traced from image-29e187e0.jpg. Mask the
  cream/dark boundary (card) and the colour field separately, order the boundary pixels by angle around the card
  centre, smooth with an 11px moving average, simplify with Douglas-Peucker at 0.2% of the card width, and map into
  the 100x64 card box. 57 points for the outline, 44 for the field.
- Both faces use the same two paths, so every colour and both card faces share one shape; only the fill changes.
- No frequency, no amplitude, no wave of ours is left in the card.

## K2 - the clean blank card 2026-12-07
- Named card design K2 (registry: /downloads/design-registry.md). Frame and colour field only: no texture, no grain,
  no crease, no shadow, no word, no symbol, no rules, no dots.
- Frame measured off his zoom image-29e187e0.jpg: thickness 2.66% of the card width (sides measure 2.2 / 2.8 / 3.0 /
  2.7%), ~13 waves across the width, outer edge range 2.16% of the width, corner radius ~6% of the width.
- Field colours stay his pixels: red 122,31,38 / blue 51,80,110 / black 20,20,22 / cream 231,220,192.
- Amplitude corrected to the measured range: 2.16% of the width peak to peak (plus/minus 1.08%), was 0.4% - the number
  had been measured but not applied.
- Edge drawn as smooth cubic Beziers over 260 sampled points, with only the fundamental and one harmonic (13 waves,
  2.1x): the five high octaves from K1 were what made the edge read as teeth instead of torn paper.
- `qa_k2.py` renders the four empty cards (red, blue, black, cream) in one row on the dark background.

## Edge and field boundary cleaned 2026-12-07 (commit 9efcdf4)
- No stroke anywhere on the frame: the 0.3-unit `SYM_FRAME_EDGE` line was drawn on the same wavy path, so at 26-40
  waves it broke into dots. The frame is now fill only, which also removes the thin dark line he saw around the
  neutral card's colour field.
- Edge frequency raised and amplitude cut: 40 waves per card width (was 26), amplitude 0.45 outer (was 0.8), 1400
  path steps. The outer boundary reads as a torn paper edge instead of a sprayed fringe.

## Torn edge settled + blank-card grid 2026-12-07 (commit 4dfe174)
- Edge frequency settled by eye against his video screenshot: 26 waves across the card width, 900 path steps,
  outer amplitude 0.8 (2.0% of the width peak to peak, his mock is 2.09%), inner field edge 0.45. 43 waves at 520
  steps rendered as speckle because each wave had only ~4 path points.
- `qa_blank.py` renders the 6x4 grid of empty cards (colour none / none+shadow / subtle / subtle+shadow / medium /
  medium+shadow x red, blue, black, neutral) straight from the real board card, with every layer above the paper
  stripped. Output `/downloads/rev/showcase/blank_grid.png`.

## Grain and torn edge back to the mock 2026-12-07 (commit 630b2d8)
- Grain restored after the flat-field pass: theme grain .03 dark / .02 light, one crease. Measured on his word-card mock the
  paper's luminance std is 2.45, i.e. it is not perfectly clean.
- Torn edge roughened: `wavyRect` amplitude .33 -> 1.4 (outer) and .19 -> .8 (inner/edge) on both faces. His mock's top edge
  moves 13px on a 622px-wide card = 2.09% of the width; ours was ~0.5%. Known gap: our wobble now has the right size but a
  lower frequency than the mock, so it reads coarser; matching it means raising the frequency inside `wavyRect`.
- The light rule on coloured cards needed no change: `body.spy .card[data-color=red|blue|assassin] .wrule` already strokes
  with the cream frame colour.

## Needs review after the 2026-12-06 cleanup
- BUG (existed before the cleanup): `ui-v2/themes/engraver/theme.js` lists six assassin symbols (skull, dagger, vial, snake, scorpion, thorns) but `ui-v2/game.js` loads `cards/sym-<name>.webp`, and only `sym-raven.webp` exists in `cards/`. Any other pick returns 404 and the black card shows no symbol. `test_game_v3.py` (assassin test) fails on it. Needs the six `sym-assassin-*.webp` built in the card pipeline, or `assassin_symbols` cut to raven. Not changed: that is card art and design.
- `test_styles.py` (style rotation) failed before the cleanup too (timeout) and still does. Style rotation may be obsolete in ui-v2.
- `symlib.js`, `sympreview.html`, `symsheet.html`, `symfilter.html`, `tools/mksymlib.py`, `tools/patch_game.py`, `tools/shot_sheet.py`: REVIEWED 2026-12-06, kept as legacy reference, nothing deleted. Evidence: symlib.js is a frozen extract (ART_SETS, wavyRect, symbolFace) of the old root game.js; its only callers are the three preview pages and tools/shot_sheet.py; nothing in ui-v2 loads it; mksymlib.py regenerates it from the removed root game.js and ui-v2/game.js lacks the end marker, so it cannot run on ui-v2; patch_game.py patched the removed file. Status: useful as a reference of the retired SVG symbols, no longer executable. Each file carries a LEGACY REFERENCE banner. Old source: `git show main:game.js`.
- `shots_relic*.py` need the old root build to show relic themes; they no longer run. Kept (relic family).
- Retargeted but not executed: rec_reveal, scen_shots, shots_assassin, shots_cmp, shots_cmp2, shots_reveal, shots_wf, tools/debug_v4.py.
- Experiment scripts whose inputs were deleted (wordArt*, wordInk*, overview.py, oneCard.py, mk_orig_paper.py, mkbaker_h1.py reads wordCards6 only): they regenerate their own inputs or are dead; left for his review.
- Old cartoon-avatar CSS (`.ava`, `.seat-ava`) is still in style.css/ui.css; left alone (design).

## 2026-12-08 - paper world, card texture, one visual identity
- PAPER-1..4: the board is a torn paper sheet on a warm desk (`assets/board-sheet.svg` mask), every panel, chip,
  button, log and header shares that paper, the dark bands between surfaces are gone (the sheet's own 1px shadow was
  the culprit) and the sheet now runs up under the clue bar. TYPE-1: variable Cormorant/Naskh at 500/600. INK-1:
  warm brown ink (`#3d3020` text, `#4a3a24` card words, `#f2e6cd` cream on colour).
- PAPER-5: the dark hairline around every card came from the per-colour `cards/card-<colour>.webp` background sitting
  behind the SVG face; removed. PAPER-6: warm card shadow (`#5b4530` 34%, dy 3.2, blur 2.2) plus
  `overflow:visible` on the card SVG, without which the shadow never left the card box.
- PAPER-7/11: per-card paper texture - seeded grain, six short scratches, specks, fibres and a worn field edge, all
  generated from the card index so a card is identical on every render and its two faces match.
- PAPER-8: the two rules on coloured cards are sand `#dcc39b` at 62% instead of the cream frame colour.
- PAPER-13: the rule width is a share of the card (0.441% of its width = 0.441 viewBox units) so PC and phone carry
  the same line weight; cream cards keep `#b9a984` at full strength, as asked twice.
- PAPER-14 (identity): every neutral black in the UI is gone - icon, card, medal, gold ring and revealed-chip
  shadows are warm brown (`rgba(58,42,24,...)`), overlays `rgba(43,32,20,.42/.34)`, `--rv-black-lo` `#000000` ->
  `#17110b`, `--bg-vig` -> `rgba(23,17,11,.55)`, panel headings on Cormorant/Naskh 600 so the type runs one way,
  and the dead shadow in `.card.revealed .face.back` removed. Zero `rgba(0,0,0,...)` left in `style.css`/`ui.css`.
- PAPER-14 (scale): one unit, `--u` = clamp(4px,.72vw,7px) on desktop and clamp(2.9px,1.75vw,4.4px) on phones;
  card radius 2.2u, board gap 1.8u / 1.6u, card word 15.5% of the card width. Measured at 1600 and 394 wide:
  card 172.3x112.5 vs 67.2x51.0, gap 12.6 vs 7.04, word 26.64 vs 10.34, radius 15.4 vs 9.68. Card ratio stays as
  approved (680:435 desktop, 4:3 phone).
- PAPER-14 (rules): stroke = max(0.441% of the card width, 2 device px), computed from `devicePixelRatio`. PC
  0.441uu = 0.76 CSS = 2.28 device px, phone 0.996uu = 0.66 CSS = 2.00 device px. A one-device-pixel line straddled
  two rows and read 24-28% lighter on the phone; with the two-pixel floor the read colour now matches within 0.6%
  per channel on red, blue, cream and black.
- Registry with every version: /downloads/design-registry.md
- SYM-2 (2026-12-08): the symbol's cast shadow is a plain neutral grey, not warm brown - `rgba(58,56,54,.30)` at
  dy 2 / blur 2 on the colour fields, `.26` on the cream card, and `rgba(140,138,134,.34)` on the black card, where
  a brown shadow on a near-black field just reads as a smudge. The metal itself stays neutral silver: no sepia, no
  tint, no change to the approved K2 cards.
