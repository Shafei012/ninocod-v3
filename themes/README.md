# Themes
One theme = one folder `themes/<name>/` holding everything visual for the cards:
`theme.js` (config), `fonts/`, `symbols/` (+ assassin set), `paper/`, `source/` (raw renders), `OFL-NOTES.md`.
Switch: `?theme=<name>` in the URL (remembered in localStorage). Default: `engraver`.
Add a style: copy `themes/engraver/`, replace assets, edit `theme.js` (name, symbols folder, paper, fonts, colours), add `<script src="themes/<name>/theme.js">` to index.html. No game code changes.
