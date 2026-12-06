import os, json
import numpy as np
from PIL import Image, ImageFilter
import scipy.ndimage as ndi
src="themes/relic/symbols"; dst="themes/relic-print/symbols"
DARK=(46,34,22); LIGHT=(246,238,220)
def conv(path):
    im=Image.open(path).convert("RGBA"); a=np.asarray(im).astype(float)
    al=a[...,3]/255; lum=(a[...,:3]@[.3,.59,.11])/255
    m=al>0.5
    lo,hi=np.percentile(lum[m],[3,97]); t=np.clip((lum-lo)/(hi-lo+1e-6),0,1)
    er=ndi.binary_erosion(m,iterations=max(2,im.width//150))
    edge=(m&~er).astype(float); edge=np.asarray(Image.fromarray((edge*255).astype("uint8")).filter(ImageFilter.GaussianBlur(.7)))/255
    outs={}
    for key,col,tone in (("",DARK,1-t),("-l",LIGHT,t)):
        tn=np.clip(tone,0,1)**0.8
        alpha=np.maximum(al*(0.12+0.88*tn)*0.92, edge*al*0.95)
        alpha=np.clip(alpha,0,1)*np.clip(al*1.5,0,1)
        rgba=np.dstack([np.full(al.shape,col[0]),np.full(al.shape,col[1]),np.full(al.shape,col[2]),alpha*255]).astype("uint8")
        outs[key]=Image.fromarray(rgba,"RGBA")
    return outs
names=[]
for f in sorted(os.listdir(src)):
    if not f.endswith(".webp"): continue
    n=f[:-5]
    if os.path.exists(f"{dst}/{n}-l.webp"): names.append(n); continue
    for k,o in conv(os.path.join(src,f)).items(): o.save(f"{dst}/{n}{k}.webp","WEBP",quality=90,method=6)
    names.append(n)
json.dump(names,open(dst+"/index.json","w")); print(len(names))
