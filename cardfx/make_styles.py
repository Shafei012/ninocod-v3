import os, json, sys
import numpy as np
from PIL import Image, ImageFilter
import scipy.ndimage as ndi
src="themes/relic/symbols"
INK=np.array((38,27,18)); CREAM=np.array((248,240,222))
def load(path):
    im=Image.open(path).convert("RGBA"); s=320/max(im.size)
    im=im.resize((max(1,int(im.width*s)),max(1,int(im.height*s))),Image.LANCZOS)
    return np.asarray(im).astype(float)
def prep(a):
    al=a[...,3]/255; m=al>0.5
    rgb=a[...,:3]
    lum=(rgb@[.3,.59,.11])/255
    lum=ndi.median_filter(lum,size=3)
    lo,hi=np.percentile(lum[m],[4,96]); t=np.clip((lum-lo)/(hi-lo+1e-6),0,1)
    thin=max(m.shape)/min(m.shape)>3 or ndi.distance_transform_edt(m).max()<9
    return al,m,rgb,t,thin
def ring(m,w):
    d=ndi.binary_dilation(m,iterations=w); return d
def fin(rgb,al,m,thin,ocol,w=3):
    # thicken thin shapes by filling a dilated body, add outline ring
    body=m
    if thin: body=ndi.binary_dilation(m,iterations=3)
    out=ring(body,w)
    H,W=m.shape; img=np.zeros((H,W,4))
    img[out,:3]=ocol; img[out,3]=255
    fill=body
    return img,fill
def comp(img,fill,rgb,al,thin):
    # body colours: original pixels where original present; for thickened margin use nearest original colour
    if thin:
        idx=ndi.distance_transform_edt(~(al>0.5),return_distances=False,return_indices=True)
        rgbn=rgb[idx[0],idx[1]]
    else: rgbn=rgb
    img[fill,:3]=rgbn[fill]; img[fill,3]=255
    return img
def save(img,path):
    o=Image.fromarray(img.clip(0,255).astype("uint8"),"RGBA")
    a=np.asarray(o).astype(float); a[...,3]=np.clip((ndi.gaussian_filter(a[...,3]/255,0.7)-.5)*3+.5,0,1)*255
    o=Image.fromarray(a.astype("uint8"),"RGBA"); o=o.crop(o.getbbox()); o.save(path,"WEBP",quality=92,method=4)
def lerp(t,stops):
    # stops: list of (pos,(r,g,b))
    pos=[p for p,_ in stops]; out=np.zeros(t.shape+(3,))
    for c in range(3): out[...,c]=np.interp(t,pos,[col[c] for _,col in stops])
    return out
def emboss(t,al):
    g=ndi.gaussian_filter(t*al,1.2); dy=ndi.sobel(g,0); dx=ndi.sobel(g,1)
    return np.clip((-dx-dy)*0.5,-1,1)
def gild(a,light):
    al,m,rgb,t,thin=prep(a)
    base=lerp(t,[(0,(92,58,14)),(0.45,(190,140,48)),(0.8,(246,208,110)),(1,(255,242,190))])
    e=emboss(t,al)[...,None]; base=base+e*60
    ocol=INK if not light else np.array((70,44,14))
    img,fill=fin(base,al,m,thin,ocol,3)
    return comp(img,fill,base,al,thin)
def wash(a,light):
    al,m,rgb,t,thin=prep(a)
    r=ndi.median_filter(rgb,size=(5,5,1))
    hsv=np.asarray(Image.fromarray(r.astype("uint8")).convert("HSV")).astype(float)
    hsv[...,1]=np.clip(hsv[...,1]*1.25,0,255); hsv[...,2]=np.clip(hsv[...,2]*(0.78 if not light else 1.0)+ (30 if light else 0),0,255)
    q=np.asarray(Image.fromarray(hsv.astype("uint8"),"HSV").convert("RGB")).astype(float)
    q=np.round(q/42)*42
    g=ndi.gaussian_filter(q,(1.4,1.4,0))
    paper=np.random.RandomState(3).normal(0,5,g.shape[:2])[...,None]
    g=g+ndi.gaussian_filter(paper,(1,1,0))*2
    if light: g=g*0.78+CREAM*0.22
    img,fill=fin(g,al,m,thin,(CREAM if light else np.array((70,52,38))),2)
    return comp(img,fill,g,al,thin)
def flat(a,light):
    al,m,rgb,t,thin=prep(a)
    tt=ndi.median_filter(ndi.gaussian_filter(t,1.5),size=11)
    lvl=np.digitize(tt,[0.34,0.70])
    pal=np.array([(40,34,48),(196,98,52),(246,232,200)]) if not light else np.array([(34,28,42),(226,128,66),(252,246,228)])
    base=pal[lvl].astype(float)
    base=ndi.median_filter(base,size=(7,7,1))
    ocol=INK if not light else CREAM
    img,fill=fin(base,al,m,thin,ocol,4)
    return comp(img,fill,base,al,thin)
STY={"gild":gild,"wash":wash,"flat":flat}
which=sys.argv[1:] or list(STY)
names=[f[:-5] for f in sorted(os.listdir(src)) if f.endswith(".webp")]
for s in which:
    d=f"themes/relic-{s}/symbols"; os.makedirs(d,exist_ok=True)
    for n in names:
        a=load(f"{src}/{n}.webp")
        save(STY[s](a,False),f"{d}/{n}.webp"); save(STY[s](a,True),f"{d}/{n}-l.webp")
    json.dump(names,open(d+"/index.json","w")); print(s,len(names))
