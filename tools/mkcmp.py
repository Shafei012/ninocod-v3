import sys; sys.path.insert(0,'/downloads/ninocod-v3/cardfx')
src=open('/downloads/ninocod-v3/cardfx/sat.py',encoding='utf-8').read().split('ssheet("#d2b88a"')[0]
g={}; exec(src,g); CW,CH=g['CW'],g['CH']
from PIL import Image, ImageDraw, ImageFont
D='/downloads/ninocod-v3/shots/'
ref=Image.open('/downloads/ninocod-v3/cardfx/elemSheetLight.png').convert('RGB').crop((30,30,30+CW,30+CH))
desk=Image.open(D+'sym-desktop-card.png').convert('RGB')
mob=Image.open(D+'sym-mobile-card.png').convert('RGB')
H=340
fit=lambda im:im.resize((int(im.width*H/im.height),H),Image.LANCZOS)
imgs=[("elemSheetLight (the design he picked)",fit(ref)),("ninocod revealed card, desktop",fit(desk)),("ninocod revealed card, mobile 390px",fit(mob))]
pad=18; lab=34
W=sum(i.width for _,i in imgs)+pad*(len(imgs)+1)
out=Image.new("RGB",(W,H+lab+pad*2),"#15161a"); d=ImageDraw.Draw(out)
f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",17)
x=pad
for name,im in imgs:
    out.paste(im,(x,lab+pad)); d.text((x,8),name,fill="#e8e2d2",font=f); x+=im.width+pad
out.save(D+'sym-compare-desktop.png'); print("saved",out.size)
