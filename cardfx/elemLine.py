s=open("sat.py").read().split('ssheet("#d2b88a"')[0];exec(s)
RT={"red":(214,160,70),"blue":(205,150,60),"black":(90,120,170),"cream":(225,170,80)}
def card_l(color,seed):
    f=hexc(FILL[color]);o=rrect(3,3,W-6,H-6,13,2.6,seed);i=rrect(15,15,W-30,H-30,9,2.2,seed+3)
    lc="#efe3c6" if color!="cream" else "#8a7650"
    return hdr(seed)+f'<path d="{o}" fill="{f}" filter="url(#sh)"/><path d="{i}" fill="none" stroke="{lc}" stroke-width="2" stroke-linejoin="round"/></svg>'
items=[("watch","red"),("compass","red"),("key","blue"),("magnifier","blue"),("raven","black"),("hourglass","cream")]
cols=sorted(set(c for _,c in items))
cd=dict(zip(cols,render_svgs([card_l(c,3+5*i) for i,c in enumerate(cols)])))
objs2={n:build_obj(n) for n,_ in items}
Sh=Image.new("RGB",(3*(CW+30)+30,2*(CH+110)+30),"#1a1a1d")
for i,(n,c) in enumerate(items):
    card=cd[c].copy();o=colorize(objs2[n],RT[c],.35)
    put2(card,o,(int(CW*.2),int(CH*.2),int(CW*.8),int(CH*.8)),True)
    x=30+(i%3)*(CW+30);y=30+(i//3)*(CH+110)
    Sh.paste(card,(x,y),card)
    sm=card.resize((61,38),Image.LANCZOS);b=Image.new("RGB",(61,38),"#1a1a1d");b.paste(sm,(0,0),sm)
    Sh.paste(b,(x,y+CH+14));Sh.paste(b.resize((122,76),Image.LANCZOS),(x+90,y+CH+14))
Sh.save("elemLine.png")
