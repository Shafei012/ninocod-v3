# LEGACY REFERENCE (2026-12-06 review, not executable as is): rebuilds symlib.js from the old root game.js (SVG symbols), which was removed. ui-v2/game.js no longer has the '/* revealed card = the locked' block, so it cannot be retargeted. The old file is in git: `git show main:game.js`.
# Evidence and status: ROADMAP.md, "Needs review after the 2026-12-06 cleanup". Kept on purpose; nothing deleted.
src=open('/downloads/ninocod-v3/game.js',encoding='utf-8').read()
def between(a,b):
    i=src.index(a); j=src.index(b,i); return src[i:j]
lib = between('const ART_SETS=[','function wavyRect(') + between('function wavyRect(','/* revealed card = the locked') + between('/* revealed card = the locked','/* ---------- host: apply actions ---------- */')
open('/downloads/ninocod-v3/symlib.js','w',encoding='utf-8').write(lib)
print('symlib',len(lib),'INK_ICONS' in lib,'SYM_FRAME' in lib)
