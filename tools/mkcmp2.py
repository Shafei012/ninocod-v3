import sys; sys.path.insert(0,'/downloads/ninocod-v3/cardfx')
src=open('/downloads/ninocod-v3/cardfx/sat.py',encoding='utf-8').read().split('ssheet("#d2b88a"')[0]
g={}; exec(src,g); CW,CH=g['CW'],g['CH']
from PIL import Image, ImageDraw, ImageFont
D='/downloads/ninocod-v3/shots/'
sheet=Image.open('/downloads/ninocod-v3/cardfx/elemSheetLight.png').convert('RGB')
ref=sheet.crop((30,30,30+CW,30+CH))
red=Image.open(D+'sym-desktop-card.png').convert('RGB')
neu=Image.open(D+'sym-neutral-card.png').convert('RGB')
ass=Image.open(D+'sym-assassin-card.png').convert('RGB')
mob=Image.open(D+'sym-mobile-card.png').convert('RGB')
f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",16)
fs=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",13)
def strip(items,H,path,title):
    pad=16; lab=30
    fit=lambda im:im.resize((int(im.width*H/im.height),H),Image.LANCZOS)
    ims=[(n,fit(im)) for n,im in items]
    W=sum(i.width for _,i in ims)+pad*(len(ims)+1)
    out=Image.new("RGB",(W,H+lab+pad*2+18),"#15161a"); d=ImageDraw.Draw(out)
    d.text((pad,6),title,fill="#f0e6cf",font=f)
    x=pad
    for name,im in ims:
        out.paste(im,(x,lab+pad)); d.text((x,lab+pad+H+4),name,fill="#9a9aa0",font=fs); x+=im.width+pad
    out.save(path); print(path,out.size)
strip([("elemSheetLight reference",ref),("red card",red),("neutral card",neu),("assassin card",ass),("mobile 390px",mob)],
      300,D+'sym-compare-cards.png',"revealed card: the design he picked vs ninocod now (no word, symbol alone)")
refmini=sheet.crop((30,30+CH+14,30+61,30+CH+14+38))
mobmini=mob.resize((61,38),Image.LANCZOS)
Z=4
def z(im): return im.resize((im.width*Z,im.height*Z),Image.NEAREST)
strip([("reference at 61x38 (phone)",z(refmini)),("ninocod at 61x38 (phone)",z(mobmini))],
      z(refmini).height,D+'sym-compare-phone.png',"same card at real phone size, magnified 4x")
