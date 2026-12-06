src=open('/downloads/ninocod-v3/game.js',encoding='utf-8').read()
def between(a,b):
    i=src.index(a); j=src.index(b,i); return src[i:j]
lib = between('const ART_SETS=[','function wavyRect(') + between('function wavyRect(','/* revealed card = the locked') + between('/* revealed card = the locked','/* ---------- host: apply actions ---------- */')
open('/downloads/ninocod-v3/symlib.js','w',encoding='utf-8').write(lib)
print('symlib',len(lib),'INK_ICONS' in lib,'SYM_FRAME' in lib)
