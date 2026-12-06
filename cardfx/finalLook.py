import re,urllib.parse as _u
s=open("sat.py").read().split("OBJ=[")[0];exec(s)
s2=open("sat.py").read();i=s2.index("def colorize");j=s2.index("LEV=");exec(s2[i:j])
ROLE={"red":((176,74,70),"#7a2a28"),"blue":((84,116,158),"#2c4568")}
for n,r in (("watch","red"),("key","blue")):
    o=build_obj(n);o=colorize(o,ROLE[r][0],.35);o.save(f"sym_{n}.png");print(n,o.size)
src=open("layoutsJ.py").read().split("css=re.sub")[0];exec(src)
n_,sx,sy,sw,sh_,k=V[3];STRIP=strip(sw,sh_,**k)
m=re.sub(r'<filter.*?</filter>','',STRIP,flags=re.S);m=re.sub(r'filter="[^"]*"','',m)
m=m.replace('style="width:100%;height:100%;display:block;overflow:visible"','width="312" height="58"');MASK=_u.quote(m)
def pc(x,y,w,h):return f'left:{x/372*100:.2f}%;top:{y/230*100:.2f}%;width:{w/372*100:.2f}%;height:{h/230*100:.2f}%'
def card(wpx,word,state,role,sym):
    rgb,ink=ROLE[role];fs=wpx/372*(26 if len(word)<6 else 22)
    maskcss=f"-webkit-mask-image:url('data:image/svg+xml;utf8,{MASK}');-webkit-mask-size:100% 100%"
    tint=''
    if state>=2:
        tint=f'<div style="position:absolute;inset:0;background:rgb{rgb};opacity:.28;mix-blend-mode:multiply;{maskcss}"></div>'
    wc=ink if state>=2 else "#2b2418"
    symh=''
    if state==3:
        symh=f'<img src="sym_{sym}.png" style="position:absolute;left:{60/372*100:.2f}%;top:{24/230*100:.2f}%;width:{252/372*100:.2f}%;height:{114/230*100:.2f}%;object-fit:contain;filter:drop-shadow({wpx/372*2:.1f}px {wpx/372*3:.1f}px {wpx/372*3:.1f}px rgba(40,25,10,.45)) drop-shadow({wpx/372*1:.1f}px {wpx/372*1.5:.1f}px {wpx/372*.8:.1f}px rgba(40,25,10,.4))">'
    return (f'<div style="position:relative;width:{wpx}px;aspect-ratio:372/230;background:url(facePaper.png) 0 0/100% 100%">{symh}'
      f'<div style="position:absolute;{pc(sx,sy,sw,sh_)}">{STRIP}<div style="position:absolute;inset:0;background:url(stripMap.png) 0 0/100% 100%;mix-blend-mode:soft-light;{maskcss}"></div>{tint}'
      f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:800 {fs:.1f}px Cairo,sans-serif;color:{wc};direction:rtl">{word}</div></div></div>')
rows=[("قلم","red","watch"),("ميكروفون","blue","key")]
T=["1 المخمّن قبل الكشف","2 قائد الفريق قبل الكشف","3 بعد الكشف"]
h_='<html><head><style>body{margin:0;background:#1a1a1d;color:#cfcfd4;font:600 15px Cairo,sans-serif;padding:24px;direction:rtl}.r{display:flex;gap:26px;margin-bottom:18px;direction:ltr}.c{display:flex;flex-direction:column;gap:6px}.s{display:flex;gap:12px;align-items:flex-end;direction:ltr}.s small{font-size:11px;color:#999;display:block}</style></head><body>'
for w,r,sy_ in rows:
    h_+='<div class="r">'
    for st in (1,2,3):
        h_+=f'<div class="c"><div style="direction:rtl">{T[st-1]}</div>{card(400,w,st,r,sy_)}<div class="s"><div>{card(61,w,st,r,sy_)}<small>61×38</small></div><div>{card(122,w,st,r,sy_)}<small>×2</small></div></div></div>'
    h_+='</div>'
open("finalLook.html","w").write(h_+'</body></html>')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pge=b.new_page(viewport={"width":1340,"height":800},device_scale_factor=1.5)
    pge.goto("file:///downloads/ninocod-v3/cardfx/finalLook.html");pge.wait_for_timeout(1500)
    pge.screenshot(path="finalLook.png",full_page=True);b.close()
