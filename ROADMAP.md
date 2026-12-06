# ninocod build roadmap
## Done
- Rules engine, lobby, rooms, Arabic/English, spymaster board, clock, tests (V4 smoke, full round, scenarios).
- Ink symbol set (chroma-key pipeline) + assassin set (6 random symbols).
- Word face = back of the same card (H1 Cormorant Garamond + Noto Naskh Arabic, optical centring).
- Theme system (below).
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
