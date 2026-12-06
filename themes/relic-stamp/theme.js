/* Theme config. A new style = a new folder themes/<name>/ with this file + assets; then add one <script> line in index.html. */
(window.NINO_THEMES=window.NINO_THEMES||{})["relic-stamp"]={
 "name": "relic-stamp",
 "title": "Relic Stamp (experiment)",
 "title_ar": "خزانة الآثار",
 "description": "Linocut/stamp: the relic silhouettes as thick flat ink masses with bold cut-out highlights and thickened thin parts. Dark ink on the light card, cream ink on colour/black cards.",
 "frame": "#f0e6cf",
 "fields": {
  "red": "#8b1f28",
  "blue": "#31557b",
  "neutral": "#e8dcc0",
  "assassin": "#14161a"
 },
 "word_face": {
  "paper": "paper/parchment.webp",
  "rule": "#8a7048",
  "ink": "#332a20",
  "latin_font": "Cormorant Garamond",
  "arabic_font": "Noto Naskh Arabic"
 },
 "symbols": "symbols/",
 "ink_split": true,
 "symbol_list": ["astrolabe", "bell", "compass-sundial", "fan", "horn", "kaleidoscope", "knight", "lorgnette", "mirror", "musicbox", "needlecase", "operaglasses", "padlock", "pocketknife", "quill", "scissors", "snuffbox", "snuffer", "sundial", "teapot", "thimble", "top", "tuningfork", "weathervane"],
 "assassin_symbols": ["assassin-dagger", "assassin-lantern", "assassin-morningstar", "assassin-poison", "assassin-ravenmask", "assassin-scorpion"],
 "fonts": {
  "Cormorant Garamond": "fonts/cormorant-latin-700.woff2",
  "Noto Naskh Arabic": "fonts/naskh-arabic-700.woff2"
 },
 "rules": [
  "no cross/coffin/noose/scale shapes",
  "animal faces hidden",
  "word face = back of the same card (same wobble seeds)",
  "symbols only after reveal"
 ]
};
