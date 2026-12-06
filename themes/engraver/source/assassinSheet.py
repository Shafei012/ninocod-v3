# assassin (black) card element sheet - SAME card style/drawing method as elemSheetLight.py:
# cream wavy frame, flat black field (#14161a), engraved metal object, soft cast + contact shadow.
# objects cut from chroma-green Muse renders with cutkey.py (hollow gaps preserved).
import sys; sys.path.insert(0,'.')
s=open("sat.py").read().split('ssheet("#d2b88a"')[0];exec(s)
RT={"black":(90,120,170)}
ITEMS=["skull","dagger","vial","snake","scorpion","thorns"]
svgs=[card_i("black",3+5*i,"#f0e6cf",'light') for i in range(len(ITEMS))]
cards=render_svgs(svgs)
Sh=Image.new("RGB",(3*(CW+30)+30,2*(CH+110)+30),"#1a1a1d")
for i,n in enumerate(ITEMS):
    card=cards[i].copy(); o=colorize(Image.open(f"assassin2/{n}.png"),RT["black"],.35)
    put2(card,o,(int(CW*.17),int(CH*.16),int(CW*.83),int(CH*.84)),True)
    x=30+(i%3)*(CW+30); y=30+(i//3)*(CH+110)
    Sh.paste(card,(x,y),card)
    sm=card.resize((61,38),Image.LANCZOS); b=Image.new("RGB",(61,38),"#1a1a1d"); b.paste(sm,(0,0),sm)
    Sh.paste(b,(x,y+CH+14)); Sh.paste(b.resize((122,76),Image.LANCZOS),(x+90,y+CH+14))
Sh.save("/downloads/assassin-set-2.png"); print(Sh.size, ITEMS)
