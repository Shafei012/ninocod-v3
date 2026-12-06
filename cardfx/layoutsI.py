import re,io,base64
src=open("mkfaces.py").read().split("import os")[0]
src=src.replace("amp=3.4","amp=AMP").replace("rim=5 ","rim=RIM ").replace('flood-opacity=".5"','flood-opacity="{SHO}" ').replace('dy="3" stdDeviation="3.5"','dy="{SHY}" stdDeviation="{SHB}"')
AMP=3.4;RIM=5;SHO=.5;SHY=3;SHB=3.5
exec(src)
V=[("1 الحالي: إطار كرافت، تجاعيد خفيفة",dict(rimc="#d2b88a",mode="light")),
("2 إطار كريمي فاتح، من غير تجاعيد",dict(rimc="#efe3c6",mode="none")),
("3 إطار كرافت غامق، تجاعيد كاملة",dict(rimc="#bf9f68",mode="full")),
("4 حافة أخشن (تموج أكبر)",dict(rimc="#d2b88a",mode="light",amp=5.5)),
("5 إطار أعرض",dict(rimc="#d2b88a",mode="light",rim=9)),
("6 إطار رفيع وظل ناعم",dict(rimc="#d2b88a",mode="light",rim=3,sho=.3,shy=2,shb=2.5))]
svgs=[]
for n,k in V:
    AMP=k.get("amp",3.4);RIM=k.get("rim",5);SHO=k.get("sho",.5);SHY=k.get("shy",3);SHB=k.get("shb",3.5)
    svgs.append(card_i("cream",3,k["rimc"],k["mode"]))
    globals().update(AMP=AMP,RIM=RIM,SHO=SHO,SHY=SHY,SHB=SHB)
ims=render_svgs(svgs)
for i,im in enumerate(ims):im.save(f"faceV{i+1}.png")
css='''*{box-sizing:border-box}body{margin:0;background:#1a1a1d;color:#ddd;font:600 15px Cairo,sans-serif;padding:16px;direction:rtl}
.row{display:flex;gap:18px;flex-wrap:wrap;margin-bottom:18px}.phone{width:360px;background:#23232a;border-radius:18px;padding:12px}
.board{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}.c{aspect-ratio:372/230;background-size:100% 100%}
.z{display:grid;grid-template-columns:repeat(3,200px);gap:14px}.z .c{width:200px}.lab{text-align:center;margin-bottom:4px}'''
h=f'<html><head><style>{css}</style></head><body><div class="row">'
for i in (0,1,2):h+=f'<div><div class="lab">{V[i][0]}</div><div class="phone"><div class="board">'+f'<div class="c" style="background-image:url(faceV{i+1}.png)"></div>'*25+'</div></div></div>'
h+='</div><div class="row">'
for i in (3,4,5):h+=f'<div><div class="lab">{V[i][0]}</div><div class="phone"><div class="board">'+f'<div class="c" style="background-image:url(faceV{i+1}.png)"></div>'*25+'</div></div></div>'
h+='</div><div class="z">'+''.join(f'<div><div class="lab">{n}</div><div class="c" style="background-image:url(faceV{i+1}.png)"></div></div>' for i,(n,_) in enumerate(V))+'</div></body></html>'
open("layoutsI.html","w").write(h)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":1200,"height":900},device_scale_factor=1.5)
    pg.goto("file:///downloads/ninocod-v3/cardfx/layoutsI.html");pg.wait_for_timeout(1000)
    pg.screenshot(path="layoutsI.png",full_page=True);b.close()
