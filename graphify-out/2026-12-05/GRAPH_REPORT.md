# Graph Report - ninocod-v3  (2026-12-05)

## Corpus Check
- 106 files · ~477,151 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 19 file(s) not represented in the graph (top: .woff2 18, .patch 1)

## Summary
- 526 nodes · 1188 edges · 30 communities (18 shown, 12 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 100 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- rrect
- playwright_sync_api
- game.js
- random
- sat.py
- test_game_v3.py
- time
- re
- sat.py
- verify-content.mjs
- visual identity v1
- shots_round.py
- ninocod — mechanics brief (from Deep-mode study of codenames.game public client, local use only)
- words.js
- GATES.md
- MISMATCHES-ninocod.md
- ninocod mechanics brief
- clean_cards.py
- subprocess
- Theme system: themes/<name>/ + theme.js + ?theme= switching

## God Nodes (most connected - your core abstractions)
1. `rrect()` - 35 edges
2. `hexc()` - 32 edges
3. `wait_state()` - 17 edges
4. `S()` - 16 edges
5. `hostApply()` - 15 edges
6. `room()` - 15 edges
7. `word card (unrevealed face): four style directions A-D, word as HTML text, awaiting pick` - 15 edges
8. `renderGame()` - 13 edges
9. `render()` - 12 edges
10. `N` - 11 edges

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

## Communities (30 total, 12 thin omitted)

### Community 0 - "rrect"
Cohesion: 0.07
Nodes (53): hexc(), N, rrect(), tint(), wl(), card(), dk(), L() (+45 more)

### Community 1 - "playwright_sync_api"
Cohesion: 0.07
Nodes (4): card(), size(), board(), card()

### Community 2 - "game.js"
Cohesion: 0.10
Nodes (46): avatarFor(), broadcast(), broadcastState(), endTurn(), ensureUnder(), escapeHtml(), fitAllWords(), fitWord() (+38 more)

### Community 3 - "random"
Cohesion: 0.08
Nodes (23): blossom(), branch(), card(), grow(), layer(), leaf(), card(), hexc() (+15 more)

### Community 4 - "sat.py"
Cohesion: 0.12
Nodes (3): cut_key(), cut_obj(), cut()

### Community 5 - "test_game_v3.py"
Cohesion: 0.45
Nodes (9): assassin_ar_test(), assets_test(), cycle_test(), play_turn(), S(), setup_room(), start_server(), wait_port() (+1 more)

### Community 6 - "time"
Cohesion: 0.08
Nodes (31): shoot(), st(), turn(), wait(), click(), wait_port(), click(), make_room() (+23 more)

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
Nodes (36): cardfx/paper/*.png: Muse paper textures (laid, cold press, parchment), no text or symbols, visual identity v1, card state tokens: --cream #f2e2c4, --strip #fff, --assassin #3c4048, measured WCAG 2.1 contrast table, licences: DiceBear avatars, Mixkit SFX, OFL fonts, neutral tokens: --bg #0d1526, --bar #2b2620, --ink #f5f1e6, team tokens: --red #d94a30, --blue #2f9be0, type: Barlow Condensed 800, Inter, Cairo (+28 more)

### Community 11 - "shots_round.py"
Cohesion: 0.21
Nodes (15): run(), run(), run(), ev(), run(), click_color(), clue(), team_pages() (+7 more)

### Community 12 - "ninocod — mechanics brief (from Deep-mode study of codenames.game public client, local use only)"
Cohesion: 0.50
Nodes (3): ninocod — mechanics brief (from Deep-mode study of codenames.game public client, local use only), What ninocod implements (original code, original name, original word lists), What the original client shows (read-only study of public JS chunks)

### Community 13 - "words.js"
Cohesion: 0.67
Nodes (3): PACKS, wcShuffle(), wordSetFor()

### Community 25 - "ninocod mechanics brief"
Cohesion: 0.20
Nodes (10): ninocod mechanics brief, boardgame.io study of codenames.game, English and Arabic word lists, RTL, card mix 9/8/7/1 on a 5x5 grid, room sync: host tab authoritative over BroadcastChannel, turn cycle: clue then guesses, can end early, honest gap list vs a full product, host tab is the server, no reconnection (+2 more)

### Community 26 - "clean_cards.py"
Cohesion: 0.11
Nodes (14): hdr(), P(), put(), Q(), R(), render_svgs(), sheet(), dk() (+6 more)

### Community 27 - "subprocess"
Cohesion: 0.28
Nodes (16): assassin_ar_test(), cycle_test(), play_turn(), S(), setup_room(), start_server(), assassin_ar_test(), cycle_test() (+8 more)

### Community 30 - "Theme system: themes/<name>/ + theme.js + ?theme= switching"
Cohesion: 0.22
Nodes (9): Two-card stack: symbol card lifts to show word card, CHANGELOG-DESIGN-HISTORY.md, ROADMAP.md, Post-reveal word tag, Animated reveal (sym-in, tag-drop), Tap revealed card shows word tag (data-peek), Theme: engraver (The Old Engraver), Theme system: themes/<name>/ + theme.js + ?theme= switching (+1 more)

## Knowledge Gaps
- **34 isolated node(s):** `ASSASSIN_SYMS + makeGame picks one assassin symbol per game (game.js)`, `cardfx/wordCards4.html: font comparison sheet (F1 IM Fell+Amiri, F2 Cinzel+Aref Ruqaa, F3 Garamond+Scheherazade)`, `cardfx/wordCards.py: renders the word-card direction sheet with playwright`, `cardfx/wordCards2.py: round-2 word-card directions (no symbols, paper textures)`, `cardfx/wordCards3.py: word face as the back of the symbol card (same frame/edge/paper), 3 typography variants` (+29 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 160 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **12 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `symbol pipeline: Muse, cut_obj, colorize, place, sheet, symbolFace` connect `sat.py` to `rrect`, `visual identity v1`, `sat.py`?**
  _High betweenness centrality (0.254) - this node is a cross-community bridge._
- **Are the 31 inferred relationships involving `rrect()` (e.g. with `P()` and `Q()`) actually correct?**
  _`rrect()` has 31 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ASSASSIN_SYMS + makeGame picks one assassin symbol per game (game.js)`, `cardfx/wordCards4.html: font comparison sheet (F1 IM Fell+Amiri, F2 Cinzel+Aref Ruqaa, F3 Garamond+Scheherazade)`, `cardfx/wordCards.py: renders the word-card direction sheet with playwright` to the rest of the system?**
  _34 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `rrect` be split into smaller, more focused modules?**
  _Cohesion score 0.06956521739130435 - nodes in this community are weakly interconnected._
- **Why does `canonical design facts` connect `visual identity v1` to `sat.py`?**
  _High betweenness centrality (0.237) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `hexc()` (e.g. with `P()` and `Q()`) actually correct?**
  _`hexc()` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `playwright_sync_api` be split into smaller, more focused modules?**
  _Cohesion score 0.07226890756302522 - nodes in this community are weakly interconnected._