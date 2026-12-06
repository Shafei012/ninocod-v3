import os
s=open("sat.py").read().split('ssheet("#d2b88a"')[0];exec(s)
import numpy as np
from PIL import Image,ImageFilter
import scipy.ndimage as ndi
def build_obj_path(p):
    g=np.asarray(Image.open(p).convert("L").resize((1000,1000),Image.LANCZOS)).astype(float)
    lab,n=ndi.label(g>235)
    edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    obj=~np.isin(lab,list(edge));obj=ndi.binary_opening(obj,iterations=1)
    l2,k=ndi.label(obj)
    if k>1:
        sz=ndi.sum(obj,l2,range(1,k+1));obj=l2==(1+int(np.argmax(sz)))
    obj=ndi.binary_closing(obj,iterations=3)
    ma=np.asarray(Image.fromarray((obj*255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.0)))
    ys,xs=np.where(ma>40);bb=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
    t=np.clip((np.clip(g/255,0,1)-0.1)/0.85,0,1)[...,None]
    col=(np.array((24,18,15))*(1-t)+np.array((251,247,236))*t).astype("uint8")
    return Image.fromarray(np.dstack([col,ma]),"RGBA").crop(bb)
RT={"red":(214,160,70),"blue":(205,150,60),"black":(90,120,170),"cream":(225,170,80)}
items=[("anchor","red",1),("padlock","red",2),("bell","blue",3),("spyglass","blue",4),("scissors","black",5),("medallion","cream",6)]
objs2={n:build_obj_path(f"/tmp/et/put/g{i}.png") for n,_,i in items}
os.makedirs("newobjs",exist_ok=True)
cols=sorted(set(c for _,c,_ in items))
svg=render_svgs([card_i(c,3+5*i,"#f0e6cf",'light') for i,c in enumerate(cols)])
cd=dict(zip(cols,svg))
Sh=Image.new("RGB",(3*(CW+30)+30,2*(CH+110)+30),"#1a1a1d")
for i,(n,c,_) in enumerate(items):
    card=cd[c].copy();o=colorize(objs2[n],RT[c],.35)
    o.save(f"newobjs/{n}.png")
    put2(card,o,(int(CW*.17),int(CH*.16),int(CW*.83),int(CW*.84)),True)
    x=30+(i%3)*(CW+30);y=30+(i//3)*(CH+110)
    Sh.paste(card,(x,y),card)
    sm=card.resize((61,38),Image.LANCZOS);b=Image.new("RGB",(61,38),"#1a1a1d");b.paste(sm,(0,0),sm)
    Sh.paste(b,(x,y+CH+14))
    Sh.paste(b.resize((122,76),Image.LANCZOS),(x+90,y+CH+14))
Sh.save("newsymSheet.png");print(Sh.size)
