# Graph Report - ninocod-v3  (2026-12-04)

## Corpus Check
- 97 files · ~472,928 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: .woff2 5, .patch 1)

## Summary
- 487 nodes · 1114 edges · 27 communities (16 shown, 11 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 99 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- rrect
- playwright_sync_api
- game.js
- random
- pil
- final_cards.py
- time
- re
- sat.py
- verify-content.mjs
- visual identity v1
- subprocess
- ninocod — mechanics brief (from Deep-mode study of codenames.game public client, local use only)
- words.js
- GATES.md
- MISMATCHES-ninocod.md
- ninocod mechanics brief
- test_game_v3.py

## God Nodes (most connected - your core abstractions)
1. `rrect()` - 35 edges
2. `hexc()` - 32 edges
3. `wait_state()` - 17 edges
4. `S()` - 16 edges
5. `hostApply()` - 15 edges
6. `room()` - 15 edges
7. `render()` - 12 edges
8. `N` - 11 edges
9. `openChannel()` - 11 edges
10. `renderGame()` - 11 edges

## Surprising Connections (you probably didn't know these)
- `symbol pipeline: Muse, cut_obj, colorize, place, sheet, symbolFace` --describes--> `rrect()`  [EXTRACTED]
  DESIGN.md → cardfx/cbase.py
- `shots/sym-board-multi.png: real match with revealed cards` --illustrates--> `symbolFace()`  [EXTRACTED]
  shots/sym-board-multi.png → game.js
- `hollow rule for enclosed gaps` --specifies--> `cut_obj()`  [EXTRACTED]
  DESIGN.md → cardfx/cutobj.py
- `symbol pipeline: Muse, cut_obj, colorize, place, sheet, symbolFace` --describes--> `cut_obj()`  [EXTRACTED]
  DESIGN.md → cardfx/cutobj.py
- `cardfx/wordCards.py: renders the word-card direction sheet with playwright` --illustrates--> `word card (unrevealed face): four style directions A-D, word as HTML text, awaiting pick`  [EXTRACTED]
  cardfx/wordCards.py → DESIGN.md

## Import Cycles
- None detected.

## Communities (27 total, 11 thin omitted)

### Community 0 - "rrect"
Cohesion: 0.06
Nodes (60): hexc(), N, rrect(), tint(), wl(), hdr(), P(), put() (+52 more)

### Community 1 - "playwright_sync_api"
Cohesion: 0.07
Nodes (19): run(), card(), size(), board(), card(), run(), run(), ev() (+11 more)

### Community 2 - "game.js"
Cohesion: 0.11
Nodes (40): avatarFor(), broadcast(), broadcastState(), endTurn(), escapeHtml(), hostApply(), hostTick(), iAmSpy() (+32 more)

### Community 3 - "random"
Cohesion: 0.08
Nodes (23): blossom(), branch(), card(), grow(), layer(), leaf(), card(), hexc() (+15 more)

### Community 4 - "pil"
Cohesion: 0.12
Nodes (3): cut_key(), cut_obj(), cut()

### Community 5 - "final_cards.py"
Cohesion: 0.16
Nodes (7): dk(), frame_card(), lino_svg(), lt(), put(), render_svgs(), sheet()

### Community 6 - "time"
Cohesion: 0.11
Nodes (26): click(), wait_port(), make_room(), play_round(), st(), wait(), wait_port(), clue() (+18 more)

### Community 7 - "re"
Cohesion: 0.10
Nodes (12): card(), pc(), band(), card(), clipwrap(), corners(), im(), cd() (+4 more)

### Community 8 - "sat.py"
Cohesion: 0.12
Nodes (17): card_i(), colorize(), crease_lines(), dots(), outline(), put2(), render_svgs(), ssheet() (+9 more)

### Community 9 - "verify-content.mjs"
Cohesion: 0.15
Nodes (10): banned, css, ctx, html, js, langs, missing, need (+2 more)

### Community 10 - "visual identity v1"
Cohesion: 0.06
Nodes (33): cardfx/paper/*.png: Muse paper textures (laid, cold press, parchment), no text or symbols, visual identity v1, card state tokens: --cream #f2e2c4, --strip #fff, --assassin #3c4048, measured WCAG 2.1 contrast table, licences: DiceBear avatars, Mixkit SFX, OFL fonts, neutral tokens: --bg #0d1526, --bar #2b2620, --ink #f5f1e6, team tokens: --red #d94a30, --blue #2f9be0, type: Barlow Condensed 800, Inter, Cairo (+25 more)

### Community 11 - "subprocess"
Cohesion: 0.28
Nodes (16): assassin_ar_test(), cycle_test(), play_turn(), S(), setup_room(), start_server(), assassin_ar_test(), cycle_test() (+8 more)

### Community 12 - "ninocod — mechanics brief (from Deep-mode study of codenames.game public client, local use only)"
Cohesion: 0.50
Nodes (3): ninocod — mechanics brief (from Deep-mode study of codenames.game public client, local use only), What ninocod implements (original code, original name, original word lists), What the original client shows (read-only study of public JS chunks)

### Community 13 - "words.js"
Cohesion: 0.67
Nodes (3): PACKS, wcShuffle(), wordSetFor()

### Community 25 - "ninocod mechanics brief"
Cohesion: 0.20
Nodes (10): ninocod mechanics brief, boardgame.io study of codenames.game, English and Arabic word lists, RTL, card mix 9/8/7/1 on a 5x5 grid, room sync: host tab authoritative over BroadcastChannel, turn cycle: clue then guesses, can end early, honest gap list vs a full product, host tab is the server, no reconnection (+2 more)

### Community 26 - "test_game_v3.py"
Cohesion: 0.45
Nodes (9): assassin_ar_test(), assets_test(), cycle_test(), play_turn(), S(), setup_room(), start_server(), wait_port() (+1 more)

## Knowledge Gaps
- **28 isolated node(s):** `ASSASSIN_SYMS + makeGame picks one assassin symbol per game (game.js)`, `cardfx/wordCards.py: renders the word-card direction sheet with playwright`, `cardfx/wordCards2.py: round-2 word-card directions (no symbols, paper textures)`, `cardfx/wordCards3.py: word face as the back of the symbol card (same frame/edge/paper), 3 typography variants`, `cardfx/paper/*.png: Muse paper textures (laid, cold press, parchment), no text or symbols` (+23 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 145 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **11 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `symbol pipeline: Muse, cut_obj, colorize, place, sheet, symbolFace` connect `sat.py` to `rrect`, `visual identity v1`, `pil`?**
  _High betweenness centrality (0.254) - this node is a cross-community bridge._
- **Are the 31 inferred relationships involving `rrect()` (e.g. with `P()` and `Q()`) actually correct?**
  _`rrect()` has 31 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ASSASSIN_SYMS + makeGame picks one assassin symbol per game (game.js)`, `cardfx/wordCards.py: renders the word-card direction sheet with playwright`, `cardfx/wordCards2.py: round-2 word-card directions (no symbols, paper textures)` to the rest of the system?**
  _28 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `rrect` be split into smaller, more focused modules?**
  _Cohesion score 0.06049382716049383 - nodes in this community are weakly interconnected._
- **Why does `canonical design facts` connect `visual identity v1` to `sat.py`?**
  _High betweenness centrality (0.234) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `hexc()` (e.g. with `P()` and `Q()`) actually correct?**
  _`hexc()` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `playwright_sync_api` be split into smaller, more focused modules?**
  _Cohesion score 0.07058823529411765 - nodes in this community are weakly interconnected._