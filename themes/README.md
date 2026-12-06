# Themes
One theme = one folder `themes/<name>/` holding everything visual for the cards:
`theme.js` (config), `fonts/`, `symbols/` (+ assassin set), `paper/`, `source/` (raw renders), `OFL-NOTES.md`.
Switch: `?theme=<name>` in the URL (remembered in localStorage). Default: `engraver`, which lives in `ui-v2/themes/engraver/` (the live build). The old copy in this folder was removed 2026-12-06 (it was a stale subset: same 48 files, older theme.js, no `cards/`). The folders here are the parked relic family, kept on purpose.
Add a style: copy `themes/engraver/`, replace assets, edit `theme.js` (name, symbols folder, paper, fonts, colours), add `<script src="themes/<name>/theme.js">` to index.html. No game code changes.
