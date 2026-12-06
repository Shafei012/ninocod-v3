import os, numpy as np
from PIL import Image, ImageFilter
s=open("sat.py").read().split('ssheet("#d2b88a"')[0];exec(s)
RT={"red":(214,160,70),"blue":(205,150,60),"black":(90,120,170),"cream":(225,170,80)}
items=[("anchor","red"),("padlock","red"),("bell","blue"),("spyglass","blue"),("scissors","black"),("medallion","cream")]
objs={n:Image.open(f"newobjs/{n}.png") for n,_ in items}
cols=["red","blue","black","cream"]
svg=render_svgs([card_i(c,3+5*i,"#f0e6cf",'light') for i,c in enumerate(cols)])
cd=dict(zip(cols,svg)); CWc,CHc=svg[0].size
def place(card,obj,th=0.60,tw=0.66):
    s2=min(CHc*th/obj.height, CWc*tw/obj.width)
    r=obj.resize((max(1,int(obj.width*s2)),max(1,int(obj.height*s2))),Image.LANCZOS)
    x0=(CWc-r.width)//2; y0=int(CHc*0.50-r.height*0.5)
    al=r.split()[3]
    sh=Image.new("RGBA",card.size,(0,0,0,0))
    sh.paste(Image.new("RGBA",r.size,(0,0,0,255)),(x0+10,y0+14),al.point(lambda v:int(v*.6)));sh=sh.filter(ImageFilter.GaussianBlur(7))
    card.alpha_composite(sh)
    sh2=Image.new("RGBA",card.size,(0,0,0,0))
    sh2.paste(Image.new("RGBA",r.size,(0,0,0,255)),(x0+3,y0+5),al.point(lambda v:int(v*.55)));sh2=sh2.filter(ImageFilter.GaussianBlur(2))
    card.alpha_composite(sh2)
    card.alpha_composite(r,(x0,y0))
    return (x0,y0,x0+r.width,y0+r.height)
PAD=20
Sh=Image.new("RGB",(3*(CWc+PAD)+PAD,2*(CHc+120)+PAD),"#1a1a1d")
for i,(n,c) in enumerate(items):
    card=cd[c].copy(); box=place(card,colorize(objs[n],RT[c],.35))
    print(n,"box",box,"card",(CWc,CHc))
    x=PAD+(i%3)*(CWc+PAD); y=PAD+(i//3)*(CHc+120)
    Sh.paste(card,(x,y),card)
    sm=card.resize((61,38),Image.LANCZOS); b=Image.new("RGB",(61,38),"#1a1a1d"); b.paste(sm,(0,0),sm)
    Sh.paste(b,(x,y+CHc+14)); Sh.paste(b.resize((122,76),Image.LANCZOS),(x+90,y+CHc+14))
Sh.save("newsymSheet.png");print("sheet",Sh.size)
