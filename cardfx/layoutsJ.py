import random,math,re
def wob(w,h,amp,seed,r=7,step=6):
    rnd=random.Random(seed);pts=[]
    def side(x0,y0,x1,y1):
        L=math.hypot(x1-x0,y1-y0);n=max(2,int(L/step))
        for i in range(n):
            t=i/n;pts.append((x0+(x1-x0)*t+rnd.uniform(-amp,amp)*.5,y0+(y1-y0)*t+rnd.uniform(-amp,amp)*.5))
    m=amp+1
    side(m+r,m,w-m-r,m);side(w-m-r,m,w-m,m+r);side(w-m,m+r,w-m,h-m-r);side(w-m,h-m-r,w-m-r,h-m)
    side(w-m-r,h-m,m+r,h-m);side(m+r,h-m,m,h-m-r);side(m,h-m-r,m,m+r);side(m,m+r,m+r,m)
    # smooth with moving average
    k=len(pts);sm=[]
    for i in range(k):
        a=pts[i-1];b=pts[i];c=pts[(i+1)%k];sm.append(((a[0]+2*b[0]+c[0])/4,(a[1]+2*b[1]+c[1])/4))
    return "M"+"L".join(f"{x:.1f} {y:.1f}" for x,y in sm)+"Z"
def strip(w,h,fill,amp,seed,line="#17120f",lw=1.3,inner=False,sh=True,fo=1,noise=True):
    d=wob(w,h,amp,seed)
    ex=''
    if inner:
        d2=wob(w-10,h-10,amp*.5,seed+4).replace("M","M")
        ex=f'<path transform="translate(5 5)" d="{d2}" fill="none" stroke="{line}" stroke-width=".8" stroke-opacity=".4"/>'
    sf='filter="url(#s)"' if sh else ''
    return f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:100%;display:block;overflow:visible"><defs><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .45 0 0 0 0 .36 0 0 0 0 .2 0 0 0 .2 0"/><feComposite in2="SourceGraphic" operator="in"/></filter><filter id="s" x="-10%" y="-20%" width="120%" height="150%"><feDropShadow dx="0" dy="1.5" stdDeviation="1.4" flood-opacity=".45"/></filter></defs><path d="{d}" fill="{fill}" fill-opacity="{fo}" {sf}/>'+('<path d="'+d+'" fill="#fff" filter="url(#n)"/>' if noise else '')+f'<path d="{d}" fill="none" stroke="{line}" stroke-width="{lw}" stroke-opacity=".85"/>{ex}</svg>'
W,H=372,230
# (label, x,y,w,h, svg kwargs)
V=[("1 شريط متوسط، داخل بهامش 36px",36,150,300,50,dict(fill="#dcc999",amp=2.6,seed=5)),
("2 شريط أعلى وأعرض (ارتفاع 62)",24,136,324,64,dict(fill="#dcc999",amp=2.6,seed=8)),
("3 شريط ملتصق بالإطار الداخلي (عرض كامل)",18,156,336,48,dict(fill="#d5c08c",amp=3.2,seed=11)),
("4 شريط بخط داخلي رفيع (إطار مزدوج)",30,146,312,58,dict(fill="#dcc999",amp=2.6,seed=5,inner=True)),
("5 شريط بلا تعبئة (خط حبر وظل خفيف على الورق)",36,150,300,50,dict(fill="#c9b27f",fo=.28,amp=2.6,seed=5,sh=False,noise=False)),
("6 شريط فاتح (نفس لون الورق، بالخط والظل فقط)",36,150,300,50,dict(fill="#ecdfc0",amp=2.6,seed=5))]
def card(v):
    n,x,y,w,h,k=v
    return f'<div class="c" style="background-image:url(faceV4.png)"><div style="position:absolute;left:{x/W*100:.2f}%;top:{y/H*100:.2f}%;width:{w/W*100:.2f}%;height:{h/H*100:.2f}%">{strip(w,h,**k)}</div></div>'
css=re.sub(r"Cairo","Cairo",'''*{box-sizing:border-box}body{margin:0;background:#1a1a1d;color:#ddd;font:600 15px Cairo,sans-serif;padding:16px;direction:rtl}
.row{display:flex;gap:18px;flex-wrap:wrap;margin-bottom:18px}.phone{width:360px;background:#23232a;border-radius:18px;padding:12px}
.board{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}.c{position:relative;aspect-ratio:372/230;background-size:100% 100%}
.z{display:grid;grid-template-columns:repeat(3,230px);gap:14px}.z .c{width:230px}.lab{text-align:center;margin-bottom:4px;max-width:360px}''')
def phone(v):return f'<div><div class="lab">{v[0]}</div><div class="phone"><div class="board">'+card(v)*25+'</div></div></div>'
h=f'<html><head><style>{css}</style></head><body><div class="row">'+''.join(phone(v) for v in V[:3])+'</div><div class="row">'+''.join(phone(v) for v in V[3:])+'</div><div class="z">'+''.join(f'<div><div class="lab">{v[0]}</div>{card(v)}</div>' for v in V)+'</div></body></html>'
open("layoutsJ.html","w").write(h)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":1220,"height":900},device_scale_factor=1.5)
    pg.goto("file:///downloads/ninocod-v3/cardfx/layoutsJ.html");pg.wait_for_timeout(1000)
    pg.screenshot(path="layoutsJ.png",full_page=True);b.close()
