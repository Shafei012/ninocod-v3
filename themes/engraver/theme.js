/* Theme config. A new style = a new folder themes/<name>/ with this file + assets; then add one <script> line in index.html. */
(window.NINO_THEMES=window.NINO_THEMES||{}).engraver={
 "name": "engraver",
 "title": "The Old Engraver",
 "title_ar": "النقّاش القديم",
 "description": "Antique engraved cards: wobbly cream frame, parchment paper, engraved metal symbols with soft cast shadow, Cormorant Garamond + Noto Naskh type.",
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
 "assassin_symbols": [
  "assassin-skull",
  "assassin-dagger",
  "assassin-vial",
  "assassin-snake",
  "assassin-scorpion",
  "assassin-thorns"
 ],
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
