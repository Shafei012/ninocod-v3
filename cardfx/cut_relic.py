import os, glob, json, sys
import numpy as np
from PIL import Image, ImageFilter
import scipy.ndimage as ndi
MAP={"hunting-horn":"horn","morning-star":"assassin-morningstar","bat-lantern":"assassin-batlantern","poison-ring":"assassin-poisonring","pocket-sundial-compass":"compass-sundial","astrolabe-ring":"astrolabe","brass-padlock":"padlock","folding-fan":"fan","tailor-scissors":"scissors","music-box-open":"musicbox","antique-bell":"bell","antique-anchor":"anchor","weathervane-arrow":"weathervane","snuff-box":"snuffbox","lorgnette":"lorgnette","candle-snuffer":"snuffer","spinning-top":"top","chess-knight":"knight","hand-mirror":"mirror","antique-sundial":"sundial","antique-teapot":"teapot","opera-glasses":"operaglasses","pocket-knife":"pocketknife","thimble":"thimble","tuning-fork":"tuningfork","kaleidoscope":"kaleidoscope","quill-inkwell":"quill","needle-case":"needlecase",
"skull-lantern":"assassin-lantern","curved-dagger":"assassin-dagger","poison-bottle":"assassin-poison","thorned-vine-ring":"assassin-thornring","scorpion-dark":"assassin-scorpion","raven-mask":"assassin-ravenmask"}
def cut(path,tol=70,soft=40):
    im=Image.open(path).convert("RGB"); a=np.asarray(im).astype(float)
    border=np.concatenate([a[0],a[-1],a[:,0],a[:,-1]]); bg=np.median(border,axis=0)
    d=np.sqrt(((a-bg)**2).sum(axis=2)); al=np.clip((d-tol)/soft,0,1)
    m=al>0.5; l,n=ndi.label(m)
    keep=np.zeros_like(m)
    for i in range(1,n+1):
        c=l==i
        if c.sum()>0.0004*m.size: keep|=c
    al=np.where(keep,al,0.0)
    rgb=a.copy(); gd=(rgb[...,1]>rgb[...,0]+10)&(rgb[...,1]>rgb[...,2]+10)
    rgb[...,1]=np.where(gd,np.maximum(rgb[...,0],rgb[...,2]),rgb[...,1])
    al8=np.asarray(Image.fromarray((al*255).astype("uint8")).filter(ImageFilter.GaussianBlur(0.8)))
    ys,xs=np.where(al8>40); bb=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
    out=Image.fromarray(np.dstack([rgb.astype("uint8"),al8]),"RGBA").crop(bb)
    edge=[bb[0]<=2,bb[1]<=2,bb[2]>=im.width-2,bb[3]>=im.height-2]
    s=640/max(out.size)
    out=out.resize((int(out.width*s),int(out.height*s)),Image.LANCZOS) if s<1 else out
    if max(out.size)/min(out.size)>3.0:
        out=out.rotate(28,expand=True,resample=Image.BICUBIC); bb2=out.getbbox(); out=out.crop(bb2)
    return out,tuple(bg.astype(int)),edge
os.makedirs("themes/relic/symbols",exist_ok=True); os.makedirs("themes/relic/source",exist_ok=True)
rep=[]
SKIP={"antique-anchor","thorned-vine-ring","mortar-pestle","hand-bell"}
for f in sorted(glob.glob("themes/relic/source/muse-raw/p*/*.png")):
    k=os.path.basename(f)[:-4]
    if k in SKIP: continue
    nm=MAP[k]
    o,bg,edge=cut(f); o.save(f"themes/relic/symbols/{nm}.webp","WEBP",quality=88,method=6)
    rep.append((nm,o.size,bg,edge)); print(nm,o.size,bg,"CROPPED" if any(edge) else "")
normal=sorted(set(n for n,*_ in rep if not n.startswith("assassin-"))); ass=sorted(set(n for n,*_ in rep if n.startswith("assassin-")))
json.dump(normal,open("themes/relic/symbols/index.json","w")); print(len(normal),len(ass))
# contact sheet
W=6; cell=300; names=normal+ass; H=(len(names)+W-1)//W
sh=Image.new("RGB",(W*cell,H*cell),(120,40,40))
for i,n in enumerate(names):
    o=Image.open(f"themes/relic/symbols/{n}.webp"); o.thumbnail((cell-20,cell-20)); sh.paste(o,((i%W)*cell+(cell-o.width)//2,(i//W)*cell+(cell-o.height)//2),o)
sh.save("/tmp/relic_sheet.png")
