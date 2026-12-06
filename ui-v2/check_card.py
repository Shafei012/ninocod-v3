"""Card-style gate: the runtime card must stay on the saved elemSheetLight style and on one palette.
Run from the project root:  python3 ui-v2/check_card.py"""
import re,sys,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
U=os.path.join(R,"ui-v2")
def read(p): return open(p,encoding="utf-8").read()
theme=read(os.path.join(U,"themes/engraver/theme.js"))
game=read(os.path.join(U,"game.js"))
style=read(os.path.join(U,"style.css"))
uicss=read(os.path.join(U,"ui.css"))
fails=[]
# 1. the palette is the approved sheet's (cardfx/cbase.py FILL)
for name,hexv in (("red","#7b1f27"),("blue","#34506f"),("neutral","#e8dcc0"),("assassin","#141416")):
    if '"%s": "%s"'%(name,hexv) not in theme: fails.append("theme card.fields %s != %s"%(name,hexv))
if '"frame": "#f0e6cf"' not in theme: fails.append("theme card.frame != #f0e6cf")
# 2. the runtime reads the theme, not its own palette
if "CARD_CFG.fields" not in game: fails.append("game.js does not read CARD_CFG.fields")
# the word face material is the baked paper per colour (card_i()'s field + grain + weathering at 680x435),
# not a vector pass of my own (2026-12-06)
for c in ("cream","red","blue","black"):
    if "cards/paper-%s.webp"%c not in game: fails.append("word face lost paper-%s"%c)
# the inner dark edge line was deleted from the word face on Mohamed's instruction (2026-12-06): the card
# has the sheet's soft cut frame now, so the gate checks it is gone rather than present
if 'fill="${SYM_EDGE}"' in game: fails.append("word face still draws the inner edge line")
# 3. every card surface tints through the token, never a raw fill
for col in ("red","blue","assassin"):
    if "--card-field:var(--rv-%s"%col not in style: fails.append("spy/endword tint for %s is not a token"%col)
if re.search(r"\.wfield\{fill:#",style): fails.append("raw hex fill on .wfield")
# 4. no legacy per-match palettes
if "--s1-" in style or 'body[data-style="1"]' in style: fails.append("legacy style palette still present")
# 5. ui.css writes no raw hex outside its token block
i=uicss.index(":root{"); j=uicss.index("}",i)+1
leftover=sorted(set(re.findall(r"#[0-9a-fA-F]{3,6}",uicss[j:])))
if leftover not in ([],["#000"]): fails.append("raw hex in ui.css body: %s"%leftover)
# 6. the Muse ink symbol set is on disk
syms=[f for f in os.listdir(os.path.join(U,"themes/engraver/symbols")) if f.endswith(".webp")]
if len(syms)<24: fails.append("symbol set only %d webp"%len(syms))
if fails:
    print("CARD STYLE FAIL"); [print(" -",f) for f in fails]; sys.exit(1)
print("CARD STYLE OK (%d symbols, palette #7b1f27/#34506f/#e8dcc0/#141416, frame #f0e6cf)"%len(syms))
