# Graph Report - ninocod-v3  (2026-12-06)

## Corpus Check
- 156 files · ~517,463 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 40 file(s) not represented in the graph (top: .woff2 37, (none) 1, .npy 1)

## Summary
- 679 nodes · 1570 edges · 47 communities (27 shown, 20 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 128 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `eadde4f8`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- rrect
- branches.py
- game.js
- random
- sat.py
- test_game_v3.py
- layoutsH.py
- re
- sat.py
- verify-content.mjs
- visual identity v1
- playwright_sync_api
- ninocod — mechanics brief (from Deep-mode study of codenames.game public client, local use only)
- words.js
- GATES.md
- MISMATCHES-ninocod.md
- ninocod mechanics brief
- final_cards.py
- ui-v2/game.js
- ink2.py
- ink3.py
- Theme system: themes/<name>/ + theme.js + ?theme= switching
- mkfaces.py
- hexc
- clean_cards.py
- push-github.sh
- ui-v2/words.js
- draw
- time
- test_game.py
- test_game_v2.py

## God Nodes (most connected - your core abstractions)
1. `rrect()` - 35 edges
2. `hexc()` - 32 edges
3. `wait_state()` - 17 edges
4. `S()` - 16 edges
5. `hostApply()` - 15 edges
6. `hostApply()` - 15 edges
7. `room()` - 15 edges
8. `word card (unrevealed face): four style directions A-D, word as HTML text, awaiting pick` - 15 edges
9. `renderGame()` - 14 edges
10. `renderGame()` - 13 edges

## Surprising Connections (you probably didn't know these)
- `shots/sym-board-multi.png: real match with revealed cards` --illustrates--> `symbolFace()`  [EXTRACTED]
  shots/sym-board-multi.png → game.js
- `symbol pipeline: Muse, cut_obj, colorize, place, sheet, symbolFace` --describes--> `rrect()`  [EXTRACTED]
  DESIGN.md → cardfx/cbase.py
- `hollow rule for enclosed gaps` --specifies--> `cut_obj()`  [EXTRACTED]
  DESIGN.md → cardfx/cutobj.py
- `symbol pipeline: Muse, cut_obj, colorize, place, sheet, symbolFace` --describes--> `cut_obj()`  [EXTRACTED]
  DESIGN.md → cardfx/cutobj.py
- `symbol pipeline: Muse, cut_obj, colorize, place, sheet, symbolFace` --describes--> `ssheet()`  [EXTRACTED]
  DESIGN.md → cardfx/sat.py

## Import Cycles
- None detected.

## Communities (47 total, 20 thin omitted)

### Community 0 - "rrect"
Cohesion: 0.26
Nodes (8): N, tint(), wl(), card(), creases(), dots(), outline(), ribbon()

### Community 1 - "branches.py"
Cohesion: 0.48
Nodes (6): blossom(), branch(), card(), grow(), layer(), leaf()

### Community 2 - "game.js"
Cohesion: 0.10
Nodes (46): avatarFor(), broadcast(), broadcastState(), endTurn(), ensureUnder(), escapeHtml(), fitAllWords(), fitWord() (+38 more)

### Community 3 - "random"
Cohesion: 0.31
Nodes (7): card(), hexc(), N, pattern(), rrect(), tint(), wl()

### Community 4 - "sat.py"
Cohesion: 0.06
Nodes (17): cut_key(), cut_obj(), conv(), conv(), comp(), emboss(), fin(), flat() (+9 more)

### Community 5 - "test_game_v3.py"
Cohesion: 0.45
Nodes (9): assassin_ar_test(), assets_test(), cycle_test(), play_turn(), S(), setup_room(), start_server(), wait_port() (+1 more)

### Community 6 - "layoutsH.py"
Cohesion: 0.50
Nodes (3): board(), card(), strip()

### Community 7 - "re"
Cohesion: 0.06
Nodes (19): card(), pc(), card(), phone(), strip(), wob(), board(), card() (+11 more)

### Community 8 - "sat.py"
Cohesion: 0.21
Nodes (12): card_i(), colorize(), crease_lines(), dots(), hdr(), outline(), P(), put2() (+4 more)

### Community 9 - "verify-content.mjs"
Cohesion: 0.15
Nodes (10): banned, css, ctx, html, js, langs, missing, need (+2 more)

### Community 10 - "visual identity v1"
Cohesion: 0.05
Nodes (45): cardfx/paper/*.png: Muse paper textures (laid, cold press, parchment), no text or symbols, visual identity v1, card state tokens: --cream #f2e2c4, --strip #fff, --assassin #3c4048, measured WCAG 2.1 contrast table, licences: DiceBear avatars, Mixkit SFX, OFL fonts, neutral tokens: --bg #0d1526, --bar #2b2620, --ink #f5f1e6, team tokens: --red #d94a30, --blue #2f9be0, type: Barlow Condensed 800, Inter, Cairo (+37 more)

### Community 11 - "playwright_sync_api"
Cohesion: 0.06
Nodes (19): run(), card(), size(), board(), card(), run(), run(), ev() (+11 more)

### Community 12 - "ninocod — mechanics brief (from Deep-mode study of codenames.game public client, local use only)"
Cohesion: 0.50
Nodes (3): ninocod — mechanics brief (from Deep-mode study of codenames.game public client, local use only), What ninocod implements (original code, original name, original word lists), What the original client shows (read-only study of public JS chunks)

### Community 13 - "words.js"
Cohesion: 0.67
Nodes (3): PACKS, wcShuffle(), wordSetFor()

### Community 25 - "ninocod mechanics brief"
Cohesion: 0.20
Nodes (10): ninocod mechanics brief, boardgame.io study of codenames.game, English and Arabic word lists, RTL, card mix 9/8/7/1 on a 5x5 grid, room sync: host tab authoritative over BroadcastChannel, turn cycle: clue then guesses, can end early, honest gap list vs a full product, host tab is the server, no reconnection (+2 more)

### Community 26 - "final_cards.py"
Cohesion: 0.39
Nodes (7): dk(), frame_card(), lino_svg(), lt(), put(), render_svgs(), sheet()

### Community 27 - "ui-v2/game.js"
Cohesion: 0.09
Nodes (46): broadcast(), broadcastState(), endTurn(), ensureUnder(), escapeHtml(), fitAllWords(), fitWord(), grainDefs() (+38 more)

### Community 28 - "ink2.py"
Cohesion: 0.25
Nodes (13): rrect(), bare(), card_i(), crease_lines(), dots(), hdr(), outline(), P() (+5 more)

### Community 29 - "ink3.py"
Cohesion: 0.24
Nodes (11): card_i(), crease_lines(), dots(), hdr(), outline(), P(), put(), Q() (+3 more)

### Community 30 - "Theme system: themes/<name>/ + theme.js + ?theme= switching"
Cohesion: 0.22
Nodes (9): Two-card stack: symbol card lifts to show word card, CHANGELOG-DESIGN-HISTORY.md, ROADMAP.md, Post-reveal word tag, Animated reveal (sym-in, tag-drop), Tap revealed card shows word tag (data-peek), Theme: engraver (The Old Engraver), Theme system: themes/<name>/ + theme.js + ?theme= switching (+1 more)

### Community 31 - "mkfaces.py"
Cohesion: 0.21
Nodes (8): card_i(), crease_lines(), dots(), hdr(), outline(), P(), Q(), R()

### Community 32 - "hexc"
Cohesion: 0.62
Nodes (9): hexc(), card(), dk(), L(), lt(), M(), N_(), O() (+1 more)

### Community 33 - "clean_cards.py"
Cohesion: 0.38
Nodes (7): hdr(), P(), put(), Q(), R(), render_svgs(), sheet()

### Community 36 - "ui-v2/words.js"
Cohesion: 0.67
Nodes (3): PACKS, wcShuffle(), wordSetFor()

### Community 44 - "time"
Cohesion: 0.05
Nodes (34): shoot(), st(), turn(), wait(), click(), run(), run(), click() (+26 more)

### Community 45 - "test_game.py"
Cohesion: 0.61
Nodes (8): assassin_ar_test(), cycle_test(), play_turn(), S(), setup_room(), start_server(), wait_port(), wait_state()

### Community 46 - "test_game_v2.py"
Cohesion: 0.30
Nodes (13): assassin_ar_test(), cycle_test(), play_turn(), S(), setup_room(), start_server(), wait_port(), wait_state() (+5 more)

## Knowledge Gaps
- **34 isolated node(s):** `ASSASSIN_SYMS + makeGame picks one assassin symbol per game (game.js)`, `cardfx/wordCards4.html: font comparison sheet (F1 IM Fell+Amiri, F2 Cinzel+Aref Ruqaa, F3 Garamond+Scheherazade)`, `cardfx/wordCards.py: renders the word-card direction sheet with playwright`, `cardfx/wordCards2.py: round-2 word-card directions (no symbols, paper textures)`, `cardfx/wordCards3.py: word face as the back of the symbol card (same frame/edge/paper), 3 typography variants` (+29 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 210 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **20 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `symbol pipeline: Muse, cut_obj, colorize, place, sheet, symbolFace` connect `visual identity v1` to `sat.py`, `ink2.py`, `sat.py`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Are the 31 inferred relationships involving `rrect()` (e.g. with `P()` and `Q()`) actually correct?**
  _`rrect()` has 31 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ASSASSIN_SYMS + makeGame picks one assassin symbol per game (game.js)`, `cardfx/wordCards4.html: font comparison sheet (F1 IM Fell+Amiri, F2 Cinzel+Aref Ruqaa, F3 Garamond+Scheherazade)`, `cardfx/wordCards.py: renders the word-card direction sheet with playwright` to the rest of the system?**
  _34 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `game.js` be split into smaller, more focused modules?**
  _Cohesion score 0.09993011879804332 - nodes in this community are weakly interconnected._
- **Why does `symbol spec: engraved object 58-66% of card with soft shadow` connect `visual identity v1` to `game.js`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
- **Should `sat.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06057692307692308 - nodes in this community are weakly interconnected._
- **Should `re` be split into smaller, more focused modules?**
  _Cohesion score 0.05782312925170068 - nodes in this community are weakly interconnected._