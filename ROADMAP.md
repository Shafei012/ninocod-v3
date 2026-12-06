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
