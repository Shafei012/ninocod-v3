import os, json
import numpy as np
from PIL import Image, ImageFilter
import scipy.ndimage as ndi
src="themes/relic/symbols"; dst="themes/relic-stamp/symbols"
DARK=(40,28,18); LIGHT=(248,240,222)
def conv(path):
    im=Image.open(path).convert("RGBA"); s=300/max(im.size)
    im=im.resize((max(1,int(im.width*s)),max(1,int(im.height*s))),Image.LANCZOS)
    a=np.asarray(im).astype(float); al=a[...,3]/255; m=al>0.5
    lum=(a[...,:3]@[.3,.59,.11])/255
    # thicken thin shapes: dilate by a fraction of the short side
    short=min(m.shape[0],m.shape[1]); k=0
    dist=ndi.distance_transform_edt(m); thick=dist.max()*2
    pad=max(0,int(round(0.20*max(m.shape)*0.12-thick*0.3)))
    pad=min(pad,10)
    mm=ndi.binary_dilation(m,iterations=pad) if pad>0 else m
    mm=ndi.binary_closing(mm,iterations=3)
    mm=ndi.binary_fill_holes(mm) & ~(ndi.binary_fill_holes(m)&~m&(ndi.distance_transform_edt(~m)>0)&False)
    # keep real holes (hollow gaps) larger than a size
    holes=ndi.binary_fill_holes(m)&~m
    lab,n=ndi.label(holes); keep=np.zeros_like(m)
    for i in range(1,n+1):
        c=lab==i
        if c.sum()>0.004*m.sum(): keep|=c
    mm=ndi.binary_dilation(m,iterations=pad) if pad>0 else m.copy()
    mm=ndi.binary_fill_holes(mm)&~ndi.binary_erosion(keep,iterations=pad) if pad>0 else (ndi.binary_fill_holes(m)&~keep)
    # tone: blurred luminance -> bold highlight cutouts
    bl=ndi.gaussian_filter(lum*al,2.2)/np.maximum(ndi.gaussian_filter(al,2.2),1e-3)
    hi=np.percentile(bl[m],68); lo=np.percentile(bl[m],30)
    light=(bl>hi)&mm
    light=ndi.binary_opening(light,iterations=2)
    # drop tiny light specks
    lab,n=ndi.label(light); lk=np.zeros_like(light)
    for i in range(1,n+1):
        c=lab==i
        if c.sum()>0.006*mm.sum(): lk|=c
    # keep a solid rim so the outline stays bold
    rim=mm&~ndi.binary_erosion(mm,iterations=max(2,pad//2+2))
    ink=mm&~(lk&~rim)
    out={}
    for key,col in (("",DARK),("-l",LIGHT)):
        al8=ndi.gaussian_filter(ink.astype(float),0.9)
        al8=np.clip((al8-0.5)*3+0.5,0,1)
        rgba=np.dstack([np.full(al8.shape,col[0]),np.full(al8.shape,col[1]),np.full(al8.shape,col[2]),al8*255]).astype("uint8")
        o=Image.fromarray(rgba,"RGBA"); o=o.crop(o.getbbox()); out[key]=o
    return out
names=[]
for f in sorted(os.listdir(src)):
    if not f.endswith(".webp"): continue
    n=f[:-5]
    for k,o in conv(os.path.join(src,f)).items(): o.save(f"{dst}/{n}{k}.webp","WEBP",quality=92,method=4)
    names.append(n)
json.dump(names,open(dst+"/index.json","w")); print(len(names))
