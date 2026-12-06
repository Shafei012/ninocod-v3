# ninocod changelog and design history (newest last)
Read with DESIGN.md (current facts), DECISIONS.md (his choices) and ROADMAP.md (plan). One line per change,
oldest first; the session story in order is SESSION-2026-12-06.md.
- 12-04 Symbols: chroma-green Muse renders cut by cutkey.py; banned shapes cross/coffin/noose/scale; animal faces hidden.
- 12-04 Assassin set 2 approved: skull, dagger, vial, snake, scorpion, thorns, random per game, same card style.
- 12-05 00:12 Font round 2 (F1-F3 samples), not used in-game.
- 12-05 01:23 Word centring fixed: ink-box optical centring between two rules; sheet H1-H3. Mohamed picked H1.
- 12-05 01:27 H1 bundled in game (woff2), parchment paper texture, font-load gate (no jump), small-screen size bump + .35px stroke under 110px card width (Cormorant is only bundled in 700).
- 12-05 01:29 Theme system: assets moved ink/ -> themes/engraver/{symbols,paper,fonts,source}; theme.js config; ?theme= switching; ROADMAP.md, themes/README.md added. Tests: v4 smoke, v3, full round, scenarios, norepeat all pass.
- 12-05 01:33 Post-reveal: word stays as a small parchment tag (H1, top of card, hairline brown border), symbol shifts down 9% and scales .84. Sheet reveal-state.png. Direction from Mohamed's reference recording (label idea only, no assets copied).
- 12-05 01:40 Animated reveal (Telegram 61241925): flip, symbol appears large (x1.5) over the field, holds ~0.15s, settles up/down to place (900ms, 220ms delay), then word tag drops in from above with a small overshoot and tilt (560ms, 780ms delay). Pure CSS keyframes (sym-in, tag-drop, field-in) on .card.pop; reduced-motion disables them. Motion timing studied from reference video frames (no assets copied). Recording script rec_reveal.py, clip reveal-anim-mobile.mp4.
- 12-05 03:27 Reveal correction (Telegram 61541330): revealed card shows ONLY the symbol (centred, scale .9). Tap a revealed card = parchment word tag drops in (same tag-drop animation) and symbol shifts down; auto-hides after 2.6s, tap again hides early. Implemented with data-peek attribute (survives re-render), works for every role. Clip reveal-tap-mobile.mp4.
- 12-05 03:43 Two-card stack (Telegram 61574148): parchment tag removed. Revealed symbol card sits on top of the word card (hidden .card-under = clone of the word face). Tap = symbol card lifts (translate 4%,-80%, rotate -6deg, drop shadow, spring ease 420ms) exposing the H1 word card; drops back after 2.8s or on tap. data-peek attribute, z-index raised while lifted. Clip reveal-lift-mobile.mp4.
- 12-05 03:56 Scenario screenshots (Telegram 61596701): scen_shots.py plays 3 full games with 5 players (red/blue spy+operative+spectator) at 390px, device scale 2: red wins, blue wins, blue hits black card. Each new game re-rolls symbols. Sheets scenario-s1/s2/s3 + scenario-results. Finding: after game over unrevealed cards are not uncovered for anyone.
- 12-05 04:10 End-of-match reveal (Telegram 61623609): at game over every unpicked card flips to its color + symbol for everyone (class endrev, slightly muted to separate it from picked cards). Symbols for unpicked cards are deterministic by index so all clients match. test_round.py updated (25 symbol cards at end, endrev count). Screenshots end-reveal-*.png.
- 12-05 04:36 End reveal corrected (Telegram 61673910): at game over unpicked cards stay on their WORD face (no symbol card), tinted with the exact symbol-card field colours (#8b1f28 / #31557b / #e8dcc0 / #14161a, paper overlay off) for every role; no muted variant. Class .endword replaces .endrev. test_round.py updated.
- 12-05 19:45 Planned theme "relic" (Telegram 64364435): themes/relic/ skeleton + PROMPTS.md (10 prompts, 30 images: 24 normal + 6 black-card). Waiting on Muse quota (97% weekly, reset Dec 7 09:34) or second account via vault link. engraver untouched.

## 2026-12-05 20:14 - relic theme generated and wired
- 30 Muse renders (10 batches x 3, first account, weekly 97-99% then additional tokens, no payment) cut with cardfx/cut_relic.py (colour kept, despilled, hollow gaps keyed out) into themes/relic/symbols/*.webp: 24 normal + 6 assassin-*.
- themes/relic/theme.js (symbol_list, assassin_symbols); index.html loads it; game.js INK_ICONS/ASSASSIN_SYMS now read from the active theme config (engraver falls back to its old lists). ?theme=relic selects it.
- Raw renders kept in themes/relic/source/muse-raw. Tests: round, v3, scenarios, norepeat pass; test_v4 only the known intermittent clock failure.
- Known weak points: anchor is cross-like, thorn ring shows a rodent, thin objects (pocketknife, weathervane, kaleidoscope) read small on a card.

## 2026-12-05 20:34 - relic fixes
- Anchor replaced by a hunting horn; thorn ring replaced by a morning-star mace head (black set still 6). Thin objects (aspect > 3) rotated 28 deg so they fill more of the card. Graphify tool missing after sandbox reset: two nodes added by hand. All tests pass (test_v4 passed this run).

## 2026-12-05 21:41 - relic-print experiment
- New theme themes/relic-print (?theme=relic-print): relic symbols converted by cardfx/make_print.py to flat ink (dark ink on neutral, cream ink -l variant on red/blue/black), no 3D shadow (CSS [data-theme] rule). game.js: data-theme attribute, ink_split suffix. relic and engraver untouched.

## 2026-12-05 21:45 - relic-stamp experiment
- themes/relic-stamp (?theme=relic-stamp): cardfx/make_stamp.py turns relic silhouettes into thick flat linocut masses (thin parts thickened, bold cut-out highlights, solid rim), dark ink on neutral, cream (-l) on red/blue/black. No new Muse images. relic, relic-print, engraver untouched; shared CSS rule extended to the stamp theme.

## 2026-12-05 21:48 - three more experiments
- themes relic-gild (pressed gold, detail kept), relic-wash (gouache), relic-flat (3-colour geometric), all derived from relic webps via cardfx/make_styles.py, no new Muse images. Same ink_split suffix and CSS rule as relic-print/stamp. Comparison sheets: shots/relic-compare-desktop.png, relic-compare-mobile.png.

## 2026-12-05 22:00 - two truly generated style tests (6 hard symbols only)
- 12 new Muse renders on the first account (additional tokens; weekly counter already 100%, no payment asked): engraving (pen and ink, hatching, one red accent) and paper-cut (layered card, soft shadows). Cut into themes/relic-engrave-test and themes/relic-papercut-test (assets only, no theme.js, not selectable). Compare: shots/style-compare-desktop.png, style-compare-mobile.png. Existing themes untouched.

## 2026-12-05 22:05 - DECISION (Mohamed 65014024)
- engraver stays the primary theme. relic, relic-print, relic-stamp, relic-gild, relic-wash, relic-flat, relic-engrave-test and relic-papercut-test work is stopped. Everything is kept as is, nothing deleted. No further changes unless he asks explicitly.

## 2026-12-05 23:22 - ui-v2 started (parallel copy in ui-v2/, current game untouched)
- Audit shots of the old UI saved (ui-v2/shots/audit-*). New design system "engraver desk" (ui-v2/ui.css), chip groups mirroring the hidden selects (ui-v2/ui.js), new home screen, system sheet (ui-v2/system.html).
## 2026-12-05 23:40 - ui-v2: Arabic RTL chrome (answers from Mohamed 65428858, 65431956)
- Decisions applied: mode = classic only (no new mode), Arabic RTL as the normal UI, English kept only for the logo, the room code and other Latin content. No theme-picker UI (engraver only).
- index.html: html lang="ar" dir="rtl"; all home/lobby/game chrome strings in Arabic; logo, room-code field and lang badge forced LTR; pack option labels in Arabic.
- game.js (ui-v2 copy only, text/direction only, no rule changes): added UI_LANG="ar"; t() now always uses it; render() sets lang="ar"/dir="rtl" regardless of the word language; lang-badge shows the word language name (en/ar/fr/es). The language chips now pick the word list only.
- ui.css: RTL fixes (no letter-spacing/uppercase on Arabic, right-aligned labels, LTR for the code field) + compact desktop/mobile rules so the whole home panel fits at 1280x820 and the join row is visible on a 390x844 phone.
- Shots: ui-v2/shots/v2d-home-desk.png, v2d-home-mob.png.

## 2026-12-06 00:00 - ui-v2: lobby + game screens on the engraver desk, avatars C, MSA copy, skill tokens
Order of work in this block:
1. MSA copy pass (Mohamed 65445764). 48 replacements across index.html + STR.ar in game.js: "اعمل أوضة"→"أنشئ غرفة", "كود الأوضة"→"رمز الغرفة", "الاستقبال"→"غرفة الانتظار", "الملمّح"→"قائد الفريق", "المخمّن"→"المخمِّن", "خلطة"→"ميدان", "خلطة ليل"→"ليل", "كسب!"→"فاز!", "لقو القاتل"→"أصابوا القاتل", "فاضل"→"متبقٍ", "اتنسخ"→"تم النسخ", "الكارت"→"البطاقة", "الوقت"→"المؤقّت", "مقفول"→"بلا وقت", etc. Word lists untouched. No English strings changed.
2. Lobby rebuilt (index.html + ui.css): parchment ledger panel, two team cards with brass hairline frames, seat cards with avatar medallions, timer as chip group mirroring #timer-select (ui.js now patches the select's value setter and watches its disabled attribute so chips stay in sync), player rows as a ruled ledger with name/role/host seal, wax "ابدأ اللعبة" button, room code as a brass plaque (Latin, LTR), leave icon flipped for RTL.
3. Avatars = direction C (Mohamed 65459182): engraved symbol medallions, ring tinted by team (red/blue/neutral). 24-symbol pool from themes/engraver/symbols, assigned by sorted player id so every client agrees and up to 24 players get distinct symbols. Used in seats (58px), player rows (26px) and log lines (16px). Log entries gained an optional actor field `w` (presentation only, no rule change) so each line shows the medallion of the player who acted. Occupied spy seats now show the player's own medallion instead of the old cartoon captain face; empty seats read "مقعد فارغ".
4. Game screen restyled: parchment score plaques with team underlines, parchment turn ribbon, parchment clue strip, clue count as chips mirroring #clue-count, parchment log ledger, wax winner card with brass inner frame, brass timer plaque.
5. Applied elayadesign/ai-design-skills → skills/landing-page-design (repo identified from Mohamed's reel 65485326/65485903; already in the inventory at /downloads/ai-design-skills, local HEAD 456d9e0 = upstream). Part B rules applied as tokens in ui.css: B2 spacing scale, B3 radius + nested-radius rule, B1 type scale (every size snapped to the step below), B7 motion (base curve cubic-bezier(.22,1,.36,1), 500ms layout / 300ms colour, transform+opacity only, reduced-motion falls back to opacity), text-wrap balance/pretty. Identity fonts and the parchment/wax palette kept, per the skill's own "user's explicit direction wins" clause.
   - The assassin flash was an animated box-shadow (violates B7); it is now an opacity-only overlay.
6. Verified with check_ui.py: pack/lang/timer chips drive the real selects and game state, zero JS errors. Screens: shots/v2q-*.png (home, lobby 4p, lobby empty, game spy, game ops, winner) at 2x on 1280x820 and 390x844.

## 2026-12-06 00:00 - DESIGN.md delta (ui-v2)
- Tokens live at the end of ui/v2 ui.css: --s-* (spacing), --r-* (radius), --dur-* + --stagger (motion). New UI work must use them instead of ad-hoc values.
- Avatar system: engraved symbol medallion, team-tinted ring; symbol identity is per player, not per team.
- Log lines carry the actor so the ledger reads like a signed record.

## 2026-12-06 00:00 - queued: promo video (Mohamed 65499873), plan sent before production
- Deliverable: cinematic promo, no voice over, on-screen text + calm music, high quality. Must not be a screen recording: Playwright drives the game and captures 2x frames at fixed timesteps, ffmpeg assembles at a constant frame rate with light zoom/pan.
- Length 45-55s. 1920x1080 landscape + 1080x1920 portrait, same 6-scene script re-timed.
- Scenes: 1 home/logo + card fan, 2 create room + code, 3 lobby filling with medallions, 4 spymaster clue then symbol reveal, 5 wrong guess turn pass + log, 6 wax winner card.
- Music: free track with a license that allows use without attribution (Mixkit Free Music or Pixabay Music). License and source to be verified at download time and recorded here before use.
- Gate: an 8-10s proof of concept (two scenes) goes to Mohamed for style approval before the full render.
- Order of work: finish UI, run the theme tests, run the line-by-line code audit, then produce the video.

## 2026-12-06 - card face corrections + persistent snapshot

- Removed the field-coloured mask patch behind the word face (Mohamed, Telegram 65655054, circled on
  tiger). Word sits on the parchment; hairlines clear the glyphs.
- Restored his approved effect values: paper 0.92, grain 0.28/0.135/0.2, 3 creases at 0.28/0.22
  (widths 1.1/0.9 px native). Crease placement moved to the paper margins so nothing crosses a word
  or a hairline (the three cards he circled, 65655054).
- Start-screen hero cards now render the engraved `symbolFace()` tile instead of CSS gradients
  (65664919); logo raised above the fan.
- New: `ui-v2/shot_wordboard.py` renders the exact 25 words from his circled screenshot, desktop +
  mobile, with 3x card zooms and a computed-style probe.
- graphify rebuilt after installing `tree_sitter`, `tree_sitter_javascript`, `tree_sitter_json`,
  `tree_sitter_python`, `rapidfuzz` in the sandbox: 661 nodes / 1545 edges / 53 communities (was
  528 / 0 / 28). Old graph backed up to `graphify-out/backup-2026-12-06-graph.json` and graphify's own
  `graphify-out/2026-12-06/`. No `--force`.
- Local snapshot: `/downloads/ninocod-snapshot-2026-12-06.zip` (600,521,438 bytes) plus
  `/downloads/ninocod-snapshot-manifest-2026-12-06.txt` (sha256 of every source file + full file list).

## 2026-12-06 (later) - DECISIONS rebuilt, style presentation, no visual edits

- DECISIONS.md: corrected every December date from 2025 to 2026 (29 rows) and added the missing
  2026-12-03 card-base section with his message ids (55020544 variant 4 card, 55030955 strip 4,
  55522274 "colour subtle + shadow", plus the 20:08 / 22:09 / 22:10 / 22:11 decisions).
  `elemSheetLight.png` is recorded as a derived 4-colour sheet of the approved recipe; the image he
  approved is `cardfx/paperSym_big.png`. Old file kept at /tmp/DECISIONS.bak.
- Found and reported the gap against the current build: the role field in ui-v2 has no paper texture
  (flat colour), the frame is thinner than paperSym_big.png, and the start-screen cards overlap.
  Comparison sheet: /downloads/ninocod-approved-vs-now.png.
- Style presentation of the six agreed items (blank card, guess card, word card, font, scribble,
  texture): /downloads/ninocod-styles-sheet.png. It shows the CURRENT state, not the approved one.
- No visual edit made; waiting for Mohamed's word (Telegram 65692253 / 65692648 / 65693375).

## 2026-12-06 restore of the approved card look (ui-v2 only)

- symbolFace: thicker frame + inner dark line moved with it (5.2 / 5.56), grain back to the approved
  numbers over the role colour; parchment photo on the field tried and reverted (washed the colours).
- spy word face: `.wpaper` back to opacity 0 so the field stays the exact role colour, grain carries
  the texture.
- hero: four single engraved cards in a row, logo clear.
- Checks: check_card CARD STYLE OK, check_ui PASS (no fails), check_font FONT OK.
- New shots: v9-col-{red,blue,neutral,assassin}-{desk,mob}, v10-board-{desk,mob}, home-{desk,mob},
  blank-card-desk, font-{en,ar}-desk. Sheets: /downloads/ninocod-cards-reference.png,
  /downloads/ninocod-styles-sheet.png.

## 2026-12-06 04:07 fixed rule: every change is committed and pushed (Telegram 66253323)

- Mohamed's rule, now standing: every change = a small commit with a clear message + a push to GitHub
  in the same round. Nothing stays local. The hash goes back to him after each push; if a push fails,
  work stops and he hears about it before anything new starts.
- Recorded at the top of DECISIONS.md under "Fixed rules (قواعد ثابتة)", and in graphify as node
  `rule_commit_and_push` (source DECISIONS.md H2 Fixed rules) with `documents` edges to DECISIONS.md,
  CHANGELOG-DESIGN-HISTORY.md and tools/push-github.sh.
- New `tools/push-github.sh "message"`: stages, refuses secret-shaped filenames, commits and pushes
  `HEAD:main` to git@github.com:Shafei012/ninocod-v3.git over SSH in one step. The sandbox blocks
  changing git remotes, so there is no local `origin` entry; the push uses the URL directly.
- graphify: 674 -> 682 nodes (5 from `graphify update`, 3 added by hand for the rule and the two doc
  pages it points at), 1573 edges.

## 2026-12-06 04:33 card package from the three references (66283679, 66287570, 66288237, 66285215)

- New `cardfx/mkcardpkg.py`: draws all ten card faces at 680x460 from the references - client word card
  (English + Arabic), spymaster word card (red, blue, black, neutral) and answer card (red, blue, black,
  neutral). No bottom strip anywhere. Silver muse-etch symbols on the answer cards. Colours sampled from
  the references: red #7b1f27, blue #34506f, black #141416, cream #e8dcc0; word ink #362914 / #f2e6cf;
  rule #c9b591 on cream, cream at 62% on the colour fields.
- The package is layered, not flattened: every card is written as `01-shadow`, `02-border`, `03-field`,
  `04-notes`, `05-rules`, `06-dots`, `07-symbol`, `08-word` PNGs plus a flat 680x460 render built by
  stacking those exact layers. Assets folder carries the paper, the four symbol files and the two font
  files used (Cormorant Garamond 700, Noto Naskh Arabic 700).
- New `cardfx/mkcardpkg_check.py`: per-card pixel checks (field colour, no strip in the 80-92% height
  band, rules, dots, word contrast, symbol present and centred, cream border) - 10/10 PASS - plus the
  labelled sheet.
- Nothing in the game changed in this step: `ui-v2/game.js` and the card assets are untouched.
- Output: /downloads/ninocod-cards-pkg (flat/, layers/, assets/, sheet.png, MANIFEST.txt, checks.json)
  and /downloads/ninocod-cards.zip.

## Card face: matching the H1 reference column (measure-first iteration)

The client's reference sheet (`/downloads/image-c2119a25.jpg`) left column, H1, is the governing
target for the word card. `cardfx/match_h1.py` crops that card to 680x460, renders ours the same
size, prints a numeric comparison and writes `/downloads/ninocod-h1-vs-ours.png` (H1 left, ours
right, dark ground, shadowed composite).

Measurements now come from the script, not the eye. Keys: `paper_mean`, `paper_sd`,
`rule_top_y_pct`, `rule_bot_y_pct`, `rule_thickness_px`, `rule_len_pct`, `rule_colour`, `word_h_px`,
`word_w_pct`, `word_cy_pct`, `ink_rgb`, `left_edge_sd_px`, `left_edge_range_px`. Two bugs fixed
along the way: the content mask was built from the paper mask, so ink and rules could never be
detected; and rule length was read from every dark pixel in the row, so grain inflated it. The mask
is now a bbox inset of 18px and rule length is the longest contiguous run.

What changed in `cardfx/mkbaker_deckle.py` to close the gap:
- rules moved to 33.8% / 66.2% of card height, 49.9% long, colour #b4a382 (H1 core colour
  179,163,129), 2px
- word set at 86px Cormorant Garamond 700, tracking .025em, ink #342518 (H1 ink 48,37,20);
  measured 54px tall, 42.0% wide, centre 50.2% against H1's 55px / 41.5% / 50.5%
- paper: warm blend retuned, channel means locked to H1's [230,215,184], fine grain plus 64 flecks
- deckle: radius 46, depth up to 20px, chunkier noise, plus a cream rim drawn as an SVG stroke on
  the same polygon so the light follows the torn contour (an inset box-shadow cannot: it hugs the
  border box, not the clip path)
- shadow in the comparison composite is two blurred layers (52px and 22px)

Open: stroke weight (700 kept by instruction; soften with blur/opacity if needed), the exact paper
file, and whether the deckle is generated or scanned.

## H1 is our own output, and it is reproducible exactly

The style sheet the client sent back (`/downloads/image-c2119a25.jpg`, 2000x2244) is the output of
`cardfx/wordCards6.html` screenshotted by `cardfx/wordCards6.py` to `/downloads/word-cards-7.png`.
Regenerating that sheet reproduces it: same 2000x2244 page, mean absolute difference 1.17/255 over
the whole sheet and 1.44/255 over the H1 BAKER card - JPEG noise, nothing structural. The generator
has been in the repo since the baseline commit `5cb7097` and has not been modified since.

So the H1 card is not something to match by eye. `cardfx/mkbaker_h1.py` loads that same page, calls
its own `card()` / `HAIR` / `CREAM` / `parchment` code with the word set to BAKER, and screenshots
the one card at 680px wide. Same code path, no re-derived numbers. `mkbaker_deckle.py` and its
by-eye parameters are superseded and kept only as history.

Measured on both, same size (680x436): word height 53 vs 51 px, word width 41.5% vs 40.4%, word
centre 50.6% vs 50.4%, rules at 33.7/66.3% vs 34.2/65.4%, rule length 50.0% vs 47.9%, rule colour
[183,167,133] vs [182,161,125]. The residual is the sheet being a 408px-wide JPEG upscale against a
native 680px render.

Aspect, worth settling: the sheet's card is the live card's 100x64 viewBox (1.5625), and the game
card is the same viewBox, so the correct asset is 680x435, not 680x460 (1.478). The 680x460 figure
comes from the earlier offline package (`mkcardpkg.py`), not from the game.

## Card output size: 680x435

His call (**66364567**, 05:09): the card ratio is the one the game uses, 100x64, so 680x435 is the
standard and 680x460 is retired (it came from `cardfx/mkcardpkg.py`, my offline package, and squashes
the card 5.5% when placed in a 100x64 frame). `cardfx/mkbaker_h1.py` now renders at 4x and downscales
to exactly 680x435. The by-eye card scripts (`mkbaker_deckle.py`, `match_h1.py`, `mkcard_muse.py`,
`mkpaper_sheet.py`) moved to `cardfx/archive/` - off the live path, kept as history.

## Row-4 card strip (colour field + element)

`cardfx/mkcards4.py` renders the row-4 card - cream deckled border, colour field, Muse element with
the subtle tint and its soft shadow - through the wordCards6 pipeline (`card()`, `wavyRect`, the
parchment paper), at the game ratio 680x435. Fields are the game's own palette from `CARD_CFG` in
`ui-v2/game.js`: red #7b1f27, blue #34506f, black #141416, neutral #e8dcc0. Elements from the Muse
set (`/downloads/ninocod-v3-muse/ink`): watch, key, raven, hourglass. Tint follows the reference
strip at 66285215: sepia(.26) saturate(1.22) contrast(1.06) plus the drop shadow on colour fields,
and the darker bronze pass for the neutral field where silver would vanish on cream.
Output: `/downloads/ninocod-cards4-row4.png` (four cards, labelled, one row).

## Approved: the empty card (row 4, colour subtle .35 + shadow, no element)

He approved the empty cream card from the row-4 render (**66392661**, 05:26) and asked that every other
version of that same empty card be removed. Canonical asset: `cardfx/assets/card-face-empty.png`
(680x460, cropped from the approved row) with the full approved row kept beside it as
`cardfx/assets/card-face-empty-row.png`, and a webp copy at
`ui-v2/themes/engraver/cards/card-face-empty.webp`. The card is `card_i("cream", seed, "#f0e6cf",
"light")` from `cardfx/sat.py` - the same art the colour-subtle row uses, with no element on it.

Removed as other versions of the same empty card: `cardfx/faces/cream2.png` and the face variants
`faceV1..faceV6`, `faceV4fix`, `faceClean`, `faceNoScratch`, `facePaper`. Elements (watch, key, raven,
hourglass), the generators and their sheets are untouched. Left alone and flagged: `pcard.png`,
`orig-paper-red.png`, `oneCard_big.png`, `oneCard_61x38.png`, `paperSym_big.png` (same card family but
red field), `smoothBase.png` (the base the wordInk scripts read), and the live
`ui-v2/themes/engraver/cards/face-*.webp` faces.

## The approved empty card, now at 680x435

He settled the ratio (**66417958**, 05:42): whatever is correct is fine, and the correct one is the
game's 100x64, so 680x435. `cardfx/card_empty_435.py` renders the approved card again with the same
`card_i("cream", 18, "#f0e6cf", "light")` art and the same numbers - the only change is the height,
340x217.5 units instead of 340x230. Asset: `cardfx/assets/card-face-empty.png` (680x435) and
`ui-v2/themes/engraver/cards/card-face-empty.webp`. The 680x460 asset and the 460 row reference are
removed; the row he approved is still in the history at ccbf496.

## The weathering is now an asset, not code

His call (**66421413**, 05:44): the scratches and spots become a separate asset. `cardfx/mkweathering.py`
bakes the layer that `card_i()` used to draw inline - grain (the two lighting passes), the six crease
lines and the nine dots - into two transparent PNGs at the card's output size:
`cardfx/assets/card-weathering-light.png` (dark ink, for the cream field) and
`cardfx/assets/card-weathering-dark.png` (light ink, for the red / blue / black fields). Both are baked
from the approved cream card's seed, so every field now carries the same weathering pattern - the same
physical card.

`card_i()` takes `marks='asset'` by default and composites the matching file inside the card clip;
`marks='code'` still draws it inline, which is how the assets are baked, and `only_marks=True` returns
just the layer on transparency. Sheet scripts get the same asset, so there is one source of truth.

Unchanged, measured: the empty card re-rendered at 680x435 against the previous `card-face-empty.png`
is 0.004 mean absolute difference over RGBA, max 3 on one pixel out of 295,800 - PNG alpha rounding.

## 2026-12-06 06:31 - the sheet's red on both faces, and the symbol face matched to the sheet
- `cardfx/mkfaces_ui.py`: `FILL["red"] = (154,62,63)`; `card_i()`'s dark frame->field `edge` ring stripped; cream frame
  lifted to the sheet's 240,230,207 (`sheet_frame()`), and the 24 faces regenerated.
- `cardfx/mkpaper_ui.py`: `paper-red.webp` already carried the sheet red through `FILL["red"]=(149,61,64)` + GAIN.
- `ui-v2/style.css`: `.symink` re-sized and centred (was 70% x 52% at left 15% / top 9.5%, now 76.33% x 70.67% at
  left 11.84% / top 14.67%, which after the revealed scale(.9) is a 0.66 x 0.61 box centred on the card);
  the red/gradient panel behind the revealed face art set to transparent so no dark rim shows around the frame.
- Measured on the rendered board: field 154,62,63 (sheet 153,61,62), frame 240,230,207 (sheet 240,230,207), no dark line
  at the frame->field boundary, symbol ink centre 0.500,0.495 with height 0.615 (sheet rook 0.502,0.506 / 0.609).
- Gates: `check_card.py` CARD STYLE OK, `check_ui.py` FAILS []. `cards/MANIFEST.txt` regenerated.
- Not committed: waiting for his look (the standing gate is a screenshot before any commit or push).

## 2026-12-06 06:43 - the card art is his image (red), and the same card in blue / neutral / black
- `cardfx/mkred_from_sheet.py` (new): crop his TORCH card -> 680x435 -> inpaint the word -> `cards/card-red.webp`
  + `face-red-0..5.webp` + `paper-red.webp`. Diff against his crop: outside the word max 0, 0% of pixels over 2.
- `cardfx/mkcolours_from_red.py` (new): blue 52,80,111 / neutral 232,220,192 / black 20,20,22 from the same pixels,
  white overlay for creases, `#8a7048` rules and dots on the neutral card.
- `ui-v2/style.css`: the word face uses the card art (per role colour); the SVG `.wordframe` is hidden.
- Font unchanged (Cormorant Garamond 700): his word 327px wide, ours 314px on the same card, same letterforms.
- Gates: `check_card` CARD STYLE OK, `check_ui` FAILS []. `MANIFEST.txt` regenerated (57 files).
- Not committed: the standing gate is a screenshot before any commit or push.

## 2026-12-06 06:47 - the neutral card cleaned, plus the three fixes from his look at the sheet
- `ui-v2/style.css`: the word takes the H1 spec - Cormorant Garamond 700, `letter-spacing:.11em` - and `.card` takes
  `aspect-ratio:680/435` (was 5/3.1), so the art is never stretched horizontally. (For part of this round the tracking was
  `.072em` to match the TORCH photo; Mohamed 06:55 put it back to the H1 `.11em`.)
- `ui-v2/game.js` `fitWord`: a Latin word is now fitted to the H1 card's own word height, `0.1278` of the card's height,
  and sits centred (the 4px nudge towards the TORCH photo is gone). Measured in the game: our word 314x56 against the H1
  card's 298x56 - the height matches, the width runs 5.5% wider because the H1 tracking is looser than the sheet's own.
- `ui-v2/game.js` `measureFont()` (new): the canvas measurement used one quoted family list and fell back to `serif`, so
  the metrics described a different font than the one painted; it now passes the first family alone.
- `cardfx/mkfaces_norules.py` (new): the two horizontal rules are removed from `face-<colour>-0..5.webp` only (rows
  143-150 and 281-289, x 181-498, interpolated from above and below plus grain, stopping short of the end dots). The word
  face `card-<colour>.webp` keeps its rules, as on his TORCH card.
- `cardfx/mkcolours_from_red.py`: two defects on the neutral card fixed. (1) The ink mask now only reads the band
  0.25h-0.75h of the card and only x 0.10-0.90 of each rule row - it had been taking the field's own top and bottom edges,
  and the frame at the rules' height, for rules, and painting them `#8a7048`: that was the dark brown wavy line on the
  frame and the dark ticks at the left and right edges. (2) `field_alpha` ramps across the antialiased frame->field
  boundary, so there is no light line between the two; the frame (240,230,207) and the field (232,220,192) meet directly.
- Checked at 2x on all four colours: no dark line on the frame, no light line at the boundary, rules and dots dark on the
  neutral card, word in `#352b1a`. Blue and black had neither defect.
- Gates: `check_card.py` CARD STYLE OK, `check_ui.py` FAILS []. `cards/MANIFEST.txt` regenerated (57 files).
- Not committed: the standing gate is a screenshot before any commit or push.

## 2026-12-06 07:34 - the neutral card: a darker field, and its weathering read as engraving
- `cardfx/mkcolours_from_red.py`: the neutral field is 216,205,179 (was 232,220,192, ~7% darker) and the frame stays
  240,230,207, so the step between them still reads. The CSS token `--rv-neutral` / `FILL["cream"]` are untouched: this
  is card art only.
- The source's weathering is BRIGHTER than its own field, and a cream speck on a cream field is invisible - which is why
  the neutral card looked flat. On the light field the same marks are now painted by darkening the field where the source
  is brighter (`shade = (L/Lf)**-1.2`, luminance smoothed 1px to lose the photo's jpeg blocking), so the specks, the thin
  scratches and the stains keep their own shapes and antialiasing and read as engraving. Density on the neutral card
  4.2% of the field against the red card's 2.8% - not less, as asked. Darkest speck 113 against the field's 205.
- The two rules and their end dots keep their own ink (`#8a7048`) and their own antialiased thickness, coverage straight
  from the luminance instead of a dilated mask (the dilated mask had made them thick bars).
- `field_alpha` + a 3px `erode()` core: the overlay and the darkening stay off the frame->field boundary. A half-covered
  edge pixel used to keep a trace of the red source - a 1px hairline, light on the colour cards and dark on the cream one.
  Profiles now step cleanly: neutral 224->205, blue 198->76, black 186->20, and his own red card 230->149->82.
- `cardfx/mkfaces_norules.py` re-run, so the six revealed faces carry the same field.
- Gates: `check_card.py` CARD STYLE OK, `check_ui.py` FAILS []. `cards/MANIFEST.txt` regenerated (57 files).
- Not committed: the standing gate is a screenshot before any commit or push.

## 2026-12-06 08:03 - neutral card: one sheet of paper, H1's tones (brief: "المحايد يبقى زي h1 عادي بالظبط")
- Field and frame back on H1's own values (232,220,192 / 240,230,207); the darker 216,205,179 field and the dark specks
  are gone, and so is the hairline inset.
- `cardfx/mkneutral_plain.py` rewritten around one sheet: tone map blurred 3.5px before quantising, then one seeded
  grain (rng 20261206, GRAIN 4.2) plus mottle over both zones, source mottle at 0.25 inside `erode(inside,20)`, rules
  and dots in `#8a7048`, whole card blurred 0.7px. Edge profile 230 -> 224 -> 220, no step.
- Writes `cardfx/assets/card-neutral-from-sheet.png`, `cards/card-neutral.webp`, `face-cream-0..5.webp`,
  `paper-cream.webp`. `cardfx/mkfaces_norules.py` re-run.
- New `cardfx/mkmanifest.py` so `cards/MANIFEST.txt` is one command to refresh (57 files).
- Gates: `check_card.py` CARD STYLE OK, `check_ui.py` FAILS [].
- Not committed, not pushed - waiting on him seeing the screenshots.

## 2026-12-06 08:09 - neutral card: a thin black seam (variant, waiting on him)
- He asked for a thin black frame between the field and the frame so the two zones read as separate, with nothing else
  changed. `cardfx/mkneutral_plain.py --line` draws it: a 2px ring on the boundary of the field mask (1px each side),
  blurred 0.55px so it antialiases like a printed rule, in `30,26,20` at 92% - darkest pixel 42 against the 232 field.
  The mask is blurred 1.2px and re-thresholded first, because its raw contour carries 1px stair-steps from the photo.
- The line only exists between field and frame: it follows the hand-cut shape and never touches the card's outer edge.
- The live card in `cards/` is still the plain one he approved; this variant is one command away and is not committed.

## 2026-12-06 08:12 - four ways to separate the neutral field from its frame (variants, none active)
- He called the black seam "لا بأس" and asked for four alternatives, same tones (232,220,192 / 240,230,207), same grain,
  the separation coming from something other than a printed line. `cardfx/mkneutral_alts.py` builds them, each written
  to `cardfx/assets/alt-<letter>.png`; nothing in `cards/`, nothing in the game.
- a inner shadow: a 34% shadow on the field falling away from the seam over ~14px (232 -> 185 at the seam), plus a very
  soft lift on the frame's inner edge. No line.
- b tone tilt: the field alone 8 levels darker, and the seam graduated over ~6px instead of stepped.
- c pressed crease: a 1px groove at 55% toward 52,44,33 with a light ridge on the frame side (a fold under pressure).
- d deckled edge: the field's edge cut by hand and wandered 3..11px inward, the frame's paper showing under it (the paper
  is shifted by the frame/field tone difference so the grain survives), with a tight contact shadow, a wide soft one and
  a light lip on the cut face.
- e (my own fifth): the field as a sheet lying on the frame, lit from the top left - drop shadow offset +3/+4 on the
  frame, lit edge offset -2/-3.
- Nothing activated, nothing committed.

## 2026-12-06 08:17 - the pressed crease goes live on all four colours
- He picked C (pressed crease). It is now the card's seam: `cardfx/mkneutral_plain.py` draws it by default (`--plain`
  builds without), and `crease()` in `cardfx/mkcolours_from_red.py` draws it on blue and black; `mkred_from_sheet.py`
  applies it to the red card on a copy, so its diff against his crop still proves the art is his image.
- The neutral card the game now ships is pixel-identical to the `alt-c.png` he approved (verified: max diff 0).
- On a dark field the dark groove is invisible, so the fold is turned over there: the groove lands on the cream frame
  and the lit ridge on the field. Reported to him as a deliberate choice, with the literal version offered.
- Sheet built for review: `cards-all-colours.png`, 4 word cards + 4 answer cards, same size, one crease, titles.
- Gates: `check_card.py` CARD STYLE OK, `check_ui.py` FAILS []. `cards/MANIFEST.txt` regenerated (57 files).
- Not committed, not pushed - the standing gate is his word after he sees the screenshots.

## 2026-12-06 08:21 - the crease is the word card's only; the answer face goes back to no crease
- His correction (Main 08:20): the crease (C) was asked for the word cards only; the answer cards were approved before it
  and must come back exactly as they were, with no crease at all.
- `mkfaces_norules.py` used to build the faces from `card-<colour>-from-sheet.png`, which by then carried the crease, so
  every face inherited it. It now reads `cardfx/assets/face-<colour>-from-sheet.png`, the uncreased art that each generator
  also writes. The word card and `paper-<colour>.webp` keep the crease.
- Checked at the seam, mid height: answer face red 230 -> 214 -> 174 -> 125 -> 88 (one clean step); word card red keeps the
  fold (213 -> 177 -> 204 -> 176 -> 123 -> 88). Same for blue, black and the neutral.
- Sheet rebuilt: `cards-all-colours.png`, row 1 "WORD CARD - crease", row 2 "ANSWER CARD - no crease".
- Gates: `check_card.py` CARD STYLE OK, `check_ui.py` FAILS []. `cards/MANIFEST.txt` regenerated (57 files).
- Not committed, not pushed.


- 12-06 00:12 card style fixed to the saved elemSheetLight look (ui-v2): the runtime SVG card was a redraw missing the approved plate layers. Now drawn from one palette in themes/engraver/theme.js (card block: frame #f0e6cf, frame_edge #b9a984, field_edge #17120f, fields red #7b1f27 blue #34506f neutral #e8dcc0 assassin #141416 taken from cardfx/cbase.py FILL) published as --rv-* CSS vars, with the approved paper grain (two feDiffuseLighting passes), crease lines, specks and the dark engraved inner edge ported from cardfx/sat.py card_i(mode=light). Spymaster and end-of-match tint now switch --card-field instead of painting a flat fill, so red/blue read the same on the symbol card, the spy word card and the endgame card (measured: field pixel = #7b1f27 / #34506f exactly). Removed the leftover per-match style palettes (body[data-style=1/2/3] + --s1-*/--s2-*), which swapped the whole team palette every match and was the real cause of the colour drift between screens. ui.css now has one token block (desk/parchment/wax/indigo/brass/fcard) that derives the card colours from --rv-*, and the body writes no raw hex except #000.
- 12-06 00:20 created DECISIONS.md (single list of every user choice with Telegram ids + dates); logged the H1 font choice (61204789 / re-confirmed 65595444) in DESIGN.md and GATES.md (G-FONT).
- 12-06 00:31 ran graphify and unlazy on the project (local only, nothing installed, nothing published).
  graphify: `python3 -m graphify update /downloads/ninocod-v3` refuses to overwrite - the sandbox is missing
  tree_sitter_javascript, tree_sitter_json and rapidfuzz, so extraction yields 0 nodes against the existing
  528-node graph. Existing graph.json untouched (nothing forced). unlazy: GATES.md was not in the gate
  contract format (missing OWNS before the first gate, one gate without an id, G14/G17 without CHECK/EXPECT);
  fixed, plus new runnable gates and two check scripts: ui-v2/check_card.py (CARD STYLE OK) and
  ui-v2/check_font.py (FONT OK). Ran them through unlazy's gate-check: GATES-TODAY.md 3/3 ALL MET with
  evidence digests; main ledger now parses (20 gates) with G-CARD/G-FONT/G-WIRE runnable.
- 12-06 01:25 symbol card = the cardfx original (Telegram 65816733, "no empty card" + one change at a time). `game.js` `symbolFace()` no longer redraws the card: it places `themes/engraver/cards/face-<red|blue|black|cream>-<0..5>.webp`, which is `card_i()` from `cardfx/sat.py` rendered once per field colour and seed (cream frame, role-colour field, clean paper) with `paperSym.py`'s paper bump and its bottom strip, exactly as `cardfx/paperSym_big.png`. Generated by `cardfx/mkfaces_ui.py`. My own numbers (grain .28/.135, crease .28/.22, hand-thickened frame, parchment .92) are no longer in the symbol face. `style.css` `.symink` now uses paperSym's symbol box (left 15%, top 9.5%, width 70%, height 52%). Open item: the card box is 5/3.1 on desk and 4/3 on mobile while the card is 340/230, so the face is stretched 9.1% on desk and squashed 10% on mobile until the box aspect changes.
- 12-06 01:43 symbol mask + paper, through graphify (Telegram 65844203 + 65881393 "خليه ماشي على جرفاي"). The gold-dial watch was `themes/engraver/symbols/watch.webp`; symbols now come from the muse-etch originals via `build_obj` + `colorize` + `paper_sym` (`cardfx/mk_syms_ui.py` -> `cards/sym-*.webp`, 20 of 24). New `build_clean()` step: `build_obj` kept the engraved cast shadow (a fan of long thin horizontal hatch lines, straight outer edge, behind the object). It detects those lines with a 60px horizontal opening on the 1600px original, drops them, and protects the body so the object's own horizontal engraving survives. Checked on all 24 (sheet: every symbol clean, chain and case intact). Paper: `face-*.webp` measured against `paperSym.py`'s own card at 680x460 - mean 65.5 vs 65.6, high-pass std 11.54 vs 11.63, corr 0.99, i.e. the field paper is the original's paper pixel for pixel; the only remaining difference is the 9.1% horizontal stretch from the 5/3.1 card box, untouched on instruction. Bottle/box/candle/feather still use the old app webp (no muse-etch art). Backup before touching: `/downloads/ninocod-v3-backup-2026-12-06-0139.zip`. `graphify update .` -> 674 nodes, 1566 edges, 45 communities (community names not re-labelled: `graphify label` needs an LLM key).
- 12-06 02:16 project is now a git repo (Telegram 65993474). `git init` in /downloads/ninocod-v3, branch main, first commit 5cb7097d022385b30d76a100fd66abfb2c82d240 ("baseline before any rollback"), annotated tag `baseline-2026-12-06`. 1078 files, .git 253M. .gitignore leaves out node_modules, *.zip backups, every shots/ dir, *.mp4/*.mov/*.webm, __pycache__/.pyc, .unlazy, the 75M cardfx/styleSheet*.html base64 dumps, and secret-shaped names (.env*, *.key, *.pem, *secret*, *credential*, *vault*, *.token). Secret scan over all 1078 staged files (keys, tokens, private-key headers, password=) came back empty. No remote, no push - waiting on the user to link GitHub.
- 12-06 03:07 word-card paper (Telegram 65844203, one change at a time). The word face used the app's `themes/engraver/paper/parchment.webp` photo (dark blotches, no bottom strip). New asset `ui-v2/themes/engraver/cards/paper-cream.webp` = card_i()'s own cream field + paperSym's softlight paper + the bottom strip, cropped inside the frame (`cardfx/mkpaper_ui.py`). `game.js` wordFaceSvg() now points `.wpaper` at it and no longer runs my own grain/crease/speck passes (grain .28/.135, creases .28/.22) on the word face. `style.css` `.wpaper` opacity .92 -> 1. Spymaster view unchanged: `body.spy .wpaper{opacity:0}` still drops the paper to the flat token colour. check_ui PASS (FAILS []), check_card CARD STYLE OK.
- 12-06 05:58 kraft strip deleted from the card (Telegram 66441205 "انا قصدي تحذف اللي متعلم عليه بالاخضر"). The bottom kraft band is gone from every card art the game draws: `cardfx/mkfaces_ui.py` and `cardfx/mkpaper_ui.py` no longer inject `layoutsJ.py`'s `strip()` (that injection was its only live use) and the 24 faces + the paper were regenerated without it. Deleted with it: `cardfx/layoutsStrip.py`, `cardfx/layoutsStrip.png`, `cardfx/layoutsH.py` (strip-variant sheets, nothing else used them). Kept: `cardfx/paperSym.py/.png`, `paperSym_big.png` (the strip-era approved sheet, DECISIONS.md 105 - asked Mohamed whether to delete the record too) and `layoutsJ.py`'s `strip()` helper, which the older parked sheets call.
- 12-06 06:04 card material = the approved card, exactly (Telegram 66450585 "مش دي خامة الكارت"). Two faults, both mine: (a) `mkfaces_ui.py` and `mkpaper_ui.py` ran their own paper bump + softlight(.9) on top of card_i()'s, which darkened the card and doubled its grain, and (b) the faces were rendered at 680x460 while the approved card is 680x435. Both generators now use the approved recipe verbatim - `card_i(colour, 18, "#f0e6cf", "light")` at W,H = 340x217.5 scaled 2x, the same as `cardfx/card_empty_435.py`, with no pass of mine - and write 680x435. `mkpaper_ui.py` now writes one paper per field colour (`paper-cream/red/blue/black.webp`) so the word face shows the approved material in every view; `game.js` wordFaceSvg() carries the four paper layers and CSS shows only the card's own colour. Deleted with it: the vector grain pass, `grainDefs()`, `grainLayer()`, `CARD_GRAIN` and the `.wx`/`.wgr`/`.wcf-*` layers - the symbol cards never used them, they read the baked faces, so their look is unchanged. Measured on the rendered board against `cardfx/assets/card-face-empty.png`, text-free patch: neutral mean 220.09 vs 220.40, field median 231,220,192 vs 232,220,192; red 59.41 vs 59.42, field 123,31,39 both; blue 52,81,112; black 20,19,22; high-pass detail 0.04-0.19 vs 0.00 (the coarseness is gone). `cards/MANIFEST.txt` regenerated, check_card PASS, check_ui PASS. Still not committed: Mohamed sees the screenshot first.
- 12-06 06:07 role colour back to the spymaster only (Telegram 66457069 "ايه اللي حصل في ألوان الكلمات"). The per-colour paper introduced one entry earlier was scoped `.card[data-color=red] .wp-red` etc., so it applied in EVERY view: the player board started showing the red/blue/black fields, i.e. the answer key. `style.css` now shows `paper-cream.webp` by default and swaps to the role colour only under `body.spy .card:not(.revealed)` and `.card.endword`, as before. Measured on the player board: field 231,220,192 on every card, word ink 61-63 (HEAD: 230,218,189 / 61-70). The word ink hex itself never changed - spy neutral rgb(51,42,32), spy red/blue/black rgb(244,237,219), player all rgb(51,42,32), same as 2ff85b2.
- 12-06 06:12 word face set to the H1 column of Mohamed's comparison sheet (Telegram 66464356 "استخدم خامة h1 والفونت ولون الفونت"). Measured off the sheet's H1 cards (pixel core of the glyphs, JPEG caveat): ink on cream 51,41,22 / ink on the red field 255,233,219 / word height 0.115 of card height, width 0.394 for BAKER. Three changes: (a) `theme.js` `ink_word` #332a20 -> #352b1a and the three coloured-field inks #f4eddb -> #ffe7d9 (also `--rv-ink` in style.css); (b) `style.css` letter-spacing .06em -> .11em on the word face; (c) the rule `html[lang="ar"] .card .face.front .word` set `letter-spacing:0;text-transform:none` on EVERY word whenever the UI was Arabic, so Latin words in the Arabic UI lost both the caps and the tracking the sheet shows - it is now `.card .face.front .word:lang(ar)`. `fitWord()` Latin size factor .118 -> .120 of the card width. Result against the sheet: ink 53,43,26 vs 51,41,22 (cream) and 255,232,218 vs 255,233,219 (red), word height 0.116 vs 0.115, width 0.41 vs 0.394. Open: the sheet's paper reads 239,222,190 while the game and `card-face-empty.png` read 231/232,220,192 - the sheet was built by `mkcardpkg.py`, which adds a warm pass on top of card_i(); not changed, asked Mohamed which of the two is the reference.
- 12-06 06:14 word face to the sheet's paper and edge (Telegram 66464356 + the 06:13 brief). `mkpaper_ui.py` now warms the paper with a gain (239/231, 222/220, 190/192) so the rendered field reads 240,222,189 against the sheet's 239,222,190 (it was 231,220,192); the gain is on the paper asset only - the frame is drawn by the SVG. `wordFaceSvg()` lost the inner dark edge (`<path d="${inner} ${edge}" fill="${SYM_EDGE}">`) and the `edge` wavy rect with it, so the card now has the sheet's soft cut frame instead of a thin black line inside it. Creases, specks, the hairlines and the dots and the new ink are untouched. Open question reported: the sheet's red field measures 154,62,63 while the game's token red #7b1f27 reads 128,31,38 after the warm pass - not changed.
- 12-06 08:35 row-4 match. (a) The cream frame is cut to 13-14px by `row4.silhouette()`, which redraws the card's
  outline as the FIELD's own edge offset by 13.5px +- a 1.2px wave at 132/57px - so the frame is the same width
  all the way round and the outline waves at the sheet's amplitude and wavelength instead of his card's coarser
  one (2.4-3.3px/100-210px vs 4.2-6.3px/194-388px). (b) `row4.retouch()` lifts the field's hairlines by 135% of
  their own contrast and shrinks each speck to 0.65 of its radius at 1.5x the peak. (c) `crease()` is rewritten to
  the sheet's measured seam: a 1px light ridge +15 on the frame side, a 1px dark line at 0.10 of the field on the
  dark colours and 0.35 on the cream one, and his art's own bright rim painted out first - no inversion on dark
  fields any more, because row 4 does not invert it. (d) The symbol is neutral silver on every colour: the ink art
  carries a warm cast (R-B ~30) and the cream card added sepia(.5) saturate(1.45); saturation is now .3 and the
  sepia is gone, measured R-B 9-11 against the sheet's 3-30. Scale .96 (the sheet's symbol reads ~0.72 of the card
  height, ours was 0.63-0.69 at .9). (e) The two rules and their end dots come off the answer face only; the word
  face keeps them. (f) `wavyRect` in game.js is retuned but the visible outline is the art's, not the SVG's.
  Open: our dots are still softer and larger than the sheet's, our corners are rounder, and the groove on blue and
  black is 20-40% lighter than the sheet's.

- 08:38 answer face: rules + tip dots removed across the rule's full extent (was left-half only), verified 0px run on
  red/blue/black and 11px on cream; word face unchanged (334px); game.js drops the front face rule nodes on reveal.

- 08:47 experiments tidied: `cardfx/experiments/neutral-seam-alts/` (alt-a..e + the rejected printed line) and
  `cardfx/experiments/neutral-card-variants/` (a, a2, b, c, d), each with its generator and a README row. The PNGs
  stay as the record of the 07:46 / 08:12 runs; both scripts now import the shared pipeline, which changed since,
  so re-running them no longer reproduces those bytes exactly (verified with md5).
- 08:50 documentation pass (his ask at 08:49). New `SESSION-2026-12-06.md`: the day in order, every decision, and
  every rejected / reverted / put-back item with its cause. `DESIGN.md` gains a "Current card values" table (one value
  per fact) and a "Generators: what builds what" section, and the 08:21 crease-scope section is marked superseded.
  `DECISIONS.md` gains the 08:25-08:50 block and drops the stale 680x460 parenthetical. `ROADMAP.md` marks the
  superseded crease and neutral-field decisions. Conflicts resolved to one value each: canvas 680x435, card art red
  154,62,63, cream frame 240,230,207, neutral field 232,220,192; `#8b1f28` = 139,31,40 retired, the SVG token
  `#7b1f27` is documented as a separate surface value. This changelog was also re-ordered oldest-first under its header.

## 2026-12-06 evening: Arabic UI round (not committed, awaiting his approval after screenshots)
- Card words default to Arabic; the "English" badge is removed; Arabic front-face word has letter-spacing 0.
- STR.ar wording fixed (no Latin commas, English digits, "قائد الفريق" / "المخمِّن" kept).
- Medallion = the player's own choice (24 symbols), stored on the player record (msg "sym") and in localStorage "ninocod-sym", so it stays after leave/rejoin.
- Lobby panels and clue strip: same grain + two hairlines as the card.

## 2026-12-06 21:00-21:30: repository cleanup (branch cleanup/2026-12-06, NOT committed, awaiting his approval)
Backup before anything: /downloads/ninocod-backups/ninocod-v3-before-cleanup-2026-12-06.tgz (whole repo incl. .git and shots). Rollback: `git checkout main` plus restore from that file for the untracked shots.
- G1 screenshots: deleted `shots/` (261 files) and `ui-v2/shots/` (336 files), about 339 MB, not in git, all png/jpg, nothing in ui-v2 reads them. Capture scripts kept. GATES.md / DESIGN.md / this file still name some of them as past evidence; those names are history now.
- G2 old root build: deleted game.js, index.html, style.css, words.js (identical to ui-v2/words.js), sfx/, fonts/, avatars/ (the last three byte-identical to ui-v2), test_game.py and test_game_v2.py (they served /downloads/ninocod and ninocod-v2, not this repo). Kept symlib.js with sympreview/symsheet/symfilter.html (see ROADMAP). Retargeted to ui-v2: test_v4, test_round, test_scenarios, test_game_v3, test_norepeat, test_styles, shots_round, rec_reveal, scen_shots, shots_assassin, shots_cmp, shots_cmp2, shots_reveal, shots_wf, tools/debug_v4, tools/mkwords.py. cardfx font file:// paths now point at ui-v2/fonts. Test expectations updated to the live build (webp symbol layers, Arabic UI strings).
- G3 old engraver: deleted `themes/engraver/` (48 files). All 48 are identical to ui-v2/themes/engraver except theme.js (ui-v2's is newer: card block, new colours, raven in assassin set) and ui-v2 also has `cards/`. `themes/README.md` now says where engraver lives.
- G4 cartoon avatars: deleted `ui-v2/avatars/` (6 png), `ui-v2/avatar-lab/` (16 files: wax-seal and portrait experiment, nothing else read it), `avatarFor` and `AVATARS` in ui-v2/game.js (no callers).
- G5 cardfx leftovers: deleted 91 files (39 MB of tracked files): layouts*, inkc_*, inkk_*, branch*, dir_cards*, final*, wordCards.py/2-5 and their html/png, the 11 unused woff2 in cardfx/fonts, and the old red-field outputs orig-paper-red, oneCard_big, oneCard_61x38, paperSym_big, smoothBase. Kept because the live pipeline reads them: layoutsJ.*, paperSym.*, pcard.png, wordCards6.html/.py. Full list: see the report.
- themes/relic and its family: not touched.
