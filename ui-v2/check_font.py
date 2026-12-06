"""Font gate: the card word font must be H1 (Cormorant Garamond + Noto Naskh Arabic) and must follow the
word's own script, not the page direction. Run from the project root: python3 ui-v2/check_font.py"""
import os,sys,re
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); U=os.path.join(R,"ui-v2")
theme=open(os.path.join(U,"themes/engraver/theme.js"),encoding="utf-8").read()
style=open(os.path.join(U,"style.css"),encoding="utf-8").read()
game=open(os.path.join(U,"game.js"),encoding="utf-8").read()
fails=[]
if '"latin_font": "Cormorant Garamond"' not in theme: fails.append("theme word_face.latin_font is not Cormorant Garamond")
if '"arabic_font": "Noto Naskh Arabic"' not in theme: fails.append("theme word_face.arabic_font is not Noto Naskh Arabic")
if '"Cormorant Garamond": "fonts/cormorant-latin-700.woff2"' not in theme: fails.append("cormorant woff2 not wired in theme.fonts")
if '"Noto Naskh Arabic": "fonts/naskh-arabic-700.woff2"' not in theme: fails.append("naskh woff2 not wired in theme.fonts")
if "font-family:'Cormorant Garamond','Noto Naskh Arabic',serif" not in style: fails.append("word face is not Latin-first")
if "font-family:'Noto Naskh Arabic','Cormorant Garamond',serif" not in style: fails.append("RTL word face is not Arabic-first")
if "setAttribute(\"dir\"" not in game: fails.append("word element does not carry its own dir (Latin words would get the Arabic face)")
if not re.search(r"u0600-\\u06FF", game): fails.append("no script test on the word text")
for f in ("cormorant-latin-700.woff2","naskh-arabic-700.woff2"):
    if not os.path.exists(os.path.join(U,"themes/engraver/fonts",f)): fails.append("missing font file "+f)
if fails:
    print("FONT FAIL"); [print(" -",f) for f in fails]; sys.exit(1)
print("FONT OK (H1 Cormorant Garamond + Noto Naskh Arabic, per-word dir/lang)")
