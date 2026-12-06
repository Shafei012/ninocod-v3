# DECISIONS - every choice Mohamed made, in one place

Single reference file. One line per decision, with his Telegram message id and the date/time it was
relayed. Paraphrase only, not a quote. Update this file the same day any new decision is made.

Status legend
- **confirmed** - Mohamed said it himself in that message.
- **unconfirmed** - my reading or an inference; needs his yes before it counts.
- **parked** - decided earlier, then set aside; assets kept, nothing deleted.

## Fixed rules (قواعد ثابتة)

These outrank everything below: they are about how the work is done, not about how it looks.

| since | msg id | rule | status |
|---|---|---|---|
| 2026-12-06 04:06 | **66253323** | **every change = a small commit with a clear message + a push to GitHub in the same round**; nothing stays local; report the hash after each push; if a push fails, stop and say so before starting anything new | confirmed |

How it runs: `tools/push-github.sh "message"` stages, commits and pushes to
`git@github.com:Shafei012/ninocod-v3.git` (`HEAD:main`) in one step. The sandbox blocks changing git
remotes, so there is no local `origin` entry - the push uses the URL directly. Same result, one less
moving part.

| when | msg id | decision | status |
|---|---|---|---|

## Approved card looks: the three references (2026-12-06, 04:2x)

Mohamed sent three reference images of his own card art and named what each one is. **These are the
governing references now**: they outrank my earlier proposals, the numbers in the tables below, and
the card look he rejected at 03:08. Where they disagree with anything I built, the reference wins.

| when | msg id | reference | status |
|---|---|---|---|
| 2026-12-06 04:23 | **66283679** | **client (operative) word card**: cream paper, fine grain and a few small specks, dark word centred between two thin rules each ending in a small dot, wavy cream edge, soft shadow, **no bottom strip** | confirmed (his image + his words) |
| 2026-12-06 04:25 | **66287570** | **spymaster word card**: team-colour field (red / blue / black), light word between the same two rules with dots, cream wavy edge, light texture, **no bottom strip** | confirmed |
| 2026-12-06 04:26 | **66288237** | **neutral spymaster card** belongs to the same set: cream field with a dark word between the two rules, **no bottom strip** | confirmed |
| 2026-12-06 04:24 | **66285215** | **answer card** ("colour subtle + shadow"): team-colour field with light texture, large silver symbol centred, relatively thin cream wavy edge, soft shadow, **no bottom strip**; it appears above the clue card after the answer | confirmed |

What this settles, and where it contradicts what I built:

- **No bottom strip anywhere.** The strip I added to the word card at 03:07 (65844203) is gone; the
  reference has none. It is also gone from the answer card.
- **The symbol is silver, not gold.** The answer-card reference shows the silver metal objects
  (`cardfx` muse-etch set), which is what the build already uses since 01:43 (65881393). The gold
  watch with a dial from the 00:40 snapshot is not what this reference shows.
- **Word colour follows the field**: dark on cream (client + neutral), light on red/blue/black (spymaster).
- Rules, dots and the wavy cream edge stay as they are: the references agree with what is drawn.

| 2026-12-04 23:58 | 60864569 | the card word font should feel older / antique | confirmed |
| 2026-12-05 00:10 | 60914774 | wants real font files in the game, not drawn graphics | confirmed |
| 2026-12-05 00:11 | 60919211 | may source free-for-commercial fonts (Google Fonts, FontSpace) | confirmed |
| 2026-12-05 01:22 | 61193394 | the word must sit optically centred between the two rules | confirmed |
| 2026-12-05 01:25 | **61204789** | **H1 = Cormorant Garamond + Noto Naskh Arabic is the card word font** (Latin + Arabic) | confirmed |
| 2026-12-05 01:27 | 61207953 | save fonts, cards and elements inside the game files, all under one theme name | confirmed |
| 2026-12-05 01:31 | 61221997 | show what the card looks like after the reveal | confirmed |
| 2026-12-05 03:28 | 61541330 | revealed card = symbol only; tapping it brings the word tag back | confirmed |
| 2026-12-05 04:32 | 61673910 | at match end the unanswered cards show their words, in the exact same colour as the symbol cards | confirmed |
| 2026-12-05 21:43 | 64916509 | try another style as its own theme (relic-stamp) | confirmed |
| 2026-12-05 21:49 | 64943934 | rejected the three recolour styles ("not at our level"); styles must be generated, not recoloured | confirmed |
| 2026-12-05 22:05 | 65014024 | keep engraving (engraver) as the theme | confirmed |
| 2026-12-05 23:18 | 65341898 | build the whole UI on the engraver theme | confirmed |
| 2026-12-05 23:39 | 65428858 | mode = classic only (no new mode); Arabic RTL; logo and room code stay English | confirmed |
| 2026-12-05 23:39 | 65431956 | no theme-picker UI; stay on the existing engraver | confirmed |
| 2026-12-05 23:40 | 65435368 | every old-UI leftover moves to the engraver identity, avatars included; show options before applying | confirmed |
| 2026-12-05 23:46 | 65459182 | avatar = option C (engraved symbol on a brass medallion), rim in the player's team colour | confirmed |
| 2026-12-05 23:48 | 65467266 | the repo is the one shown in the reel; download it, do not guess a name | confirmed |
| 2026-12-05 23:52 | 65485983 | the video is that repo's video; log every step; use the repos/skills/rules; apply the result to the animation UI in the engraver identity | confirmed |
| 2026-12-05 23:56 | 65499873 | cinematic promo video: no voice over, on-screen text, calm music, real high quality (2x frame capture + ffmpeg); plan first, then a short proof for approval | confirmed, plan not approved yet |
| 2026-12-06 00:01 | 65520040 | the card in the ui-v2 screenshots is not the agreed engraver card; colours drift between screens; colours must come only from shared tokens | confirmed |
| 2026-12-06 00:02 | 65524679 | the card look was finalised and saved under one named style; ui-v2 must use that style only | confirmed |
| 2026-12-06 00:19 | 65593939 | his font choice was never recorded (complaint) | confirmed |
| 2026-12-06 00:19 | 65595444 | **H1 is his confirmed card word font** (re-confirmation of 61204789) | confirmed |
| 2026-12-06 00:20 | 65598584 | keep one DECISIONS reference file, with message ids, updated on every decision | confirmed |
| 2026-12-06 01:09 | **65782290** | **H1 (Cormorant Garamond + Noto Naskh) is the only one of the six style items he chose himself**; frame thickness, grain 0.28/0.135, creases 0.28/0.22, parchment 0.92 and removing the word box were my proposals, not his picks | confirmed |
| 2026-12-06 03:08 | **not relayed** | **none of the three card images sent tonight is accepted** («ولا كارت منهم»); today's card, with the bottom strip, is rejected | confirmed |

## State after the 03:08 rejection

- The card the game shows **today** (baked `cards/face-*.webp` plate + bottom strip + muse-etch symbols) is **rejected** by Mohamed. Nothing in it is approved.
- The last card look he did **approve** is the one the game had **before today's changes**, i.e. the 00:40 snapshot `/downloads/ninocod-snapshot-2026-12-06.zip`: the card drawn as SVG at runtime (wavy frame, flat role-colour field, my grain/crease/speck passes) with the app's own symbols (`themes/engraver/symbols/*.webp`, gold watch with a dial).
- Do not treat any of today's numbers as his: the strip, the baked plate, the muse-etch symbol swap and the paper asset are all mine, filed here as proposals, not decisions.
- Style work is paused until he comes back with a direction. Commit `44d5f68` is kept as-is.
- When he says continue: the word sits centred in the area **above** the strip, the two hairlines move with it, the strip stays at the bottom. (Main's guidance 2026-12-06 03:08 - a plan for later, not his instruction.)

### Difference list: today's card vs the 00:40 card (for showing him in one line)

1. **Plate** - today the card face is a baked image (`cards/face-<colour>-<seed>.webp` from `card_i()`); at 00:40 it was drawn as SVG in the browser at runtime.
2. **Bottom strip** - today there is a cream/gold band across the bottom of the field; at 00:40 there was none.
3. **Paper** - today card_i's own softlight paper; at 00:40 a flat field with my grain/crease/speck passes on top.
4. **Symbol art** - today the muse-etch silver watch with no dial; at 00:40 the app's gold watch with a dial and hands.
5. **Symbol size and place** - today paperSym's box (left 15%, top 9.5%, 70% x 52%); at 00:40 centred at 66% x 66%.

## 2026-12-03 card base: the decisions the file was missing

Found by re-reading the chat (2026-12-06 review). These were locked before the first row above and
had never been written here.

| when | msg id | decision | status |
|---|---|---|---|
| 2026-12-03 19:48 | **55020544** | empty card base = **variant 4** (rough kraft outer edge, wavy ink frame) | confirmed |
| 2026-12-03 19:51 | **55030955** | inner strip = **variant 4** (thin wavy inner line) | confirmed |
| 2026-12-03 20:08 | - | strip sits at the bottom; the card and the symbols share **one paper texture** | confirmed |
| 2026-12-03 21:46 | **55522274** | after-reveal card style = **colour subtle + shadow**, "we've settled on this" | confirmed |
| 2026-12-03 21:49 | - | rejected the three-state sheet (`finalLook.png`); wants only the after-guess card | confirmed |
| 2026-12-03 22:09 | - | the card sent for that look: `cardfx/paperSym_big.png` + `paperSym_61x38.png` (red, pocket watch, strip, symbol on card paper) | confirmed (sent image) |
| 2026-12-03 22:10 | - | "colour subtle + shadow **for everything**" - one style, all roles, all symbols | confirmed |
| 2026-12-03 22:11 | - | after the reveal: **symbol alone**, no strip, no word; the word comes back only when the guesser taps the card | confirmed |

## Standing boundaries (apply to all work)
| when | msg id | rule | status |
|---|---|---|---|
| 2026-12-02 20:10 | 50338952 | free tiers only, not one pound spent | confirmed |
| - | 49980681 | no API key or secret in any project file; run a secret scan before delivery and report it; always send an honest weak-points list | confirmed |
| - | 61596701 | no video; send 2x screenshots instead (superseded for the promo video by 65499873) | confirmed |
| - | 65445764 | UI copy in simplified MSA, reports in Egyptian Arabic; run the theme tests and the line-by-line code audit | confirmed |

## Parked, never deleted
- relic and the style experiments relic-print / relic-stamp / relic-gild / relic-wash / relic-flat
  (64916509, 64943934, 65014024). Kept on disk, not shown, no picker.
- mode selection beyond classic (65428858).

## Not decided yet / needs his word
- **elemSheetLight card style**: his words are the label "colour subtle + shadow" (55522274, "for
  everything" at 22:10). The images behind it - `cardfx/sat-cream.png`, `cardfx/paperSym_big.png`,
  `cardfx/elemSheetLight.png` - are **mine**, and the numbers in them are mine too. Whether he ever
  approved one of those images is **unconfirmed**; per 65782290 the six style items were not his picks.
- **Open (65782290, 2026-12-06)**: he says the current cards are "not the card design at all" and that
  H1 is the only one of the six items he chose. Frozen until his decision arrives; the side-by-side
  (`/downloads/ninocod-cards-reference.png`) is with him.
- Promo video plan (65499873): plan sent, no approval yet, so no production started.
- Whether the Muse ink symbol set stays, or is swapped for the metal `cardfx` objects to match the sheet literally.

## Tooling decisions in effect (from his instructions, not his taste)
| when | msg id | decision | status |
|---|---|---|---|
| 2026-12-02 20:10 | 50338952 | free tiers only, nothing that spends money; no new installs | confirmed |
| 2026-12-06 00:28 | 65630071 | run graphify (جرافاي) and unlazy on the game code; every change goes in the file | confirmed |
| 2026-12-06 00:29 | - | run them local only: no installs, no publishing | confirmed |
| 2026-12-06 00:41 | 65664919 | approved installing the missing graphify packages (tree-sitter json/javascript, rapidfuzz) in the sandbox only; never `--force` over a non-empty graph; keep a backup first | confirmed |

## Proposals awaiting Mohamed's approval (my suggestions, NOT his decisions)

He corrected this on 2026-12-06 (Telegram **65782290**): of the six style items, **H1 is the only one
he chose himself**. Everything below was proposed or derived by me and must not be read as his word.
The build currently uses them; nothing is settled until he says so.

| item | what the build does now | what he actually said | status |
|---|---|---|---|
| card word font (H1) | Cormorant Garamond (Latin) + Noto Naskh (Arabic), per-word dir/lang | **his own pick**, re-confirmed by him | **confirmed** (61204789, 65595444, 65782290) |
| frame thickness | inner rect `wavyRect(5.2,5.0,89.6,54.0)`, inner dark line at `5.56` (frame ~3.6 units) | never gave a thickness; at 55020544 he only picked "variant 4" from a sheet I drew | proposal |
| field grain | dark 0.28, light 0.135, light neutral 0.2 | the numbers come from my own `cardfx/sat.py`; his words were only the label "colour subtle + shadow" (55522274) | proposal |
| creases (scribble) | 3 lines, dark 0.28 + light 0.22, widths 0.32/0.26, kept in the paper margins | he circled three creases he did not want (65655054); count, strength and margin placement are mine | proposal (the complaint is his) |
| parchment on the word face | opacity 0.92 | no message; the number came from the older build, not from him | proposal |
| word mask box | removed, word sits straight on the paper | he circled the box on "tiger" (65655054) | proposal (the complaint is his, the fix is mine) |
| start-screen cards | four single engraved cards in a row, approved symbols, logo clear | "this is not the card design at all" (65692253) | proposal (the complaint is his) |
| raven on the assassin card | `raven` added to `assassin_symbols` so the sheet's raven can appear | no message; done to match the sheet I drew | proposal |
| symbol set | unchanged, 30 metal objects | no message | proposal |

His own decisions that DO stand (his words, not mine): variant 4 empty card (**55020544**), variant 4
inner strip (**55030955**), strip at the bottom and one paper texture for card and symbols (20:08),
"colour subtle + shadow" as the after-reveal style (**55522274**) and "for everything" (22:10),
rejection of the three-state sheet (21:49), and symbol-alone after the reveal with the word coming
back on tap (22:11). Note: the label is his; the numbers behind it are mine.

## Implementation log (what the code does right now, not decisions)

- `symbolFace()` in `ui-v2/game.js`: frame/field geometry per the table above; grain passes at those
  values; the parchment photo was tried on the role field with `mix-blend-mode:soft-light` and
  reverted the same minute (it turned red into beige).
- `ui-v2/style.css`: `.card .face.front .word` carries no background or ring (the box he circled is
  gone); `.wpaper` 0.92 on the word face, 0 on the spymaster face so the role colour stays exact.
- `ui-v2/ui.css` + `index.html`: hero cards are four separate engraved cards in one row, symbols
  watch / hourglass / key / raven; `.logo` sits above them.
- `ui-v2/themes/engraver/theme.js`: `raven` added to `assassin_symbols`.
- Checks: `check_card.py` CARD STYLE OK, `check_font.py` FONT OK, `check_ui.py` PASS with no fails.
- Sheets: `/downloads/ninocod-cards-reference.png`, `/downloads/ninocod-styles-sheet.png`.
- **Frozen**: no further visual change until his answer arrives.

## Card output size - confirmed

- **680x435, the game's 100x64 card viewBox, is the only card output size.** His message **66364567**
  (05:09): the ratio is the one the game uses, 100x64, so 680x435 is the standard. He also asked that
  the code and the git be saved now.
- **680x460 is retired.** It came from my own offline card package (`cardfx/mkcardpkg.py`), not from
  the game, and it squashes the card 5.5% horizontally when placed in a 100x64 frame. Not to be used
  again for card output.
- H1 is reproducible, not matched: the sheet he sent is `cardfx/wordCards6.py` -> `word-cards-7.png`,
  and `cardfx/mkbaker_h1.py` renders any word card through that same pipeline.

## The empty card - confirmed

- **The row-4 empty card is the approved empty card.** His message **66392661** (05:26), replying to the
  render of the four empty cards: adopt it, upload it, and delete anything else that is another version
  of the same empty card. Asset: `cardfx/assets/card-face-empty.png` (re-rendered at 680x435, see the next bullet) + webp copy in
  `ui-v2/themes/engraver/cards/`. Treatment: colour subtle .35 + shadow, cream frame, no element.
- **Settled: the approved empty card is 680x435.** His message **66417958** (05:42): whatever is
  correct is fine, and correct is the game's 100x64. The asset is re-rendered at 680x435 with the same
  art and numbers; no 680x460 card asset is left in the repo.

## 2026-12-06 08:25-08:50: row 4, silver, no rules on the answer face

Every entry here is his words or his marked image. The numbers behind them are my measurements of his image, not his.

- **Row 4 of the six-row sheet is the reference for the card's edges, pattern and retouching**, both roles
  (66723262 / 66733839, 08:27-08:28). The numbers (frame 12-15px, outer wave 2.4-3.3 at wavelength 100-210, hairlines
  76/95 contrast, dots ~20px2 at 116, the seam's ridge + dark line) are mine.
- **The symbol is silver, not gold or brass, on all four colours** (66733839: "الرمز فضي، مش ذهبي ولا نحاسي - ده أهم فرق").
- **The two horizontal rules and the dots on their tips come off the answer cards only** (66736333 at 08:29, scoped at
  08:30: "الخطين الأفقيين اللي الكلمة/التلميح بيتوسطهم، بالنقط اللي على أطرافهم ... يتشالوا من كروت الإجابة بس.
  كروت الكلمات تفضل زي ما هي").
- **They must go from the code, not be covered** (66755319 at 08:38), proved by a pixel check at the two rule heights.
- **The pressed crease is on both roles** (08:25). This supersedes the 08:21 correction that put it on the word card
  only; the answer faces are built from the creased art.
- **The parked experiment looks stay, organised** (08:47): `cardfx/experiments/`, one folder per group, its generator
  and a README row each. Nothing there is read by the game, nothing is deleted.
- **One value per fact where the files disagreed** (08:50): card canvas 680x435, card art red 154,62,63, cream frame
  240,230,207, neutral field 232,220,192. The SVG tint token `#7b1f27` is a separate value for surfaces the SVG draws;
  `#8b1f28` is retired.

- 2026-12-06: Arabic UI decisions from Shafei: terms unchanged, English digits, red right / blue left, medallion chosen by player. See CHANGELOG-DESIGN-HISTORY.md.

- 2026-12-06 21:00 (his cleanup brief, Telegram 69551720/69551724): five groups approved for removal after checking (screenshots, old root build, old engraver copy, cartoon avatars, cardfx leftovers). `themes/relic` and its family are explicitly protected. The change sits on branch cleanup/2026-12-06 and is not committed until he approves the report.
