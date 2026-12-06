import random
exec(open("layoutsStrip.py").read().split("def strip_svg")[0])
CSSX=CSSX if 'CSSX' in dir() else ''
def strip(fill='#dcc999',seed=5,extra=''):
    r=random.Random(seed);w,h=300,62;pts=[]
    def side(x0,y0,x1,y1,n):
        for i in range(n):
            t=i/n;pts.append((x0+(x1-x0)*t+r.uniform(-1.3,1.3),y0+(y1-y0)*t+r.uniform(-1.3,1.3)))
    m=4;side(m+8,m,w-m-8,m+1,40);side(w-m-8,m+1,w-m,h-m-8,6);side(w-m,h-m-8,w-m-8,h-m,3)
    side(w-m-8,h-m,m+8,h-m-1,40);side(m+8,h-m-1,m,h-m-8,3);side(m,h-m-8,m+8,m,6)
    d="M"+"L".join(f"{a:.1f} {b:.1f}" for a,b in pts)+"Z"
    return f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg"><defs><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .45 0 0 0 0 .36 0 0 0 0 .2 0 0 0 .2 0"/><feComposite in2="SourceGraphic" operator="in"/></filter><filter id="s"><feDropShadow dx="0" dy="1.5" stdDeviation="1.6" flood-opacity=".5"/></filter></defs><path d="{d}" fill="{fill}" filter="url(#s)"/><path d="{d}" fill="#fff" filter="url(#n)"/><path d="{d}" fill="none" stroke="#17120f" stroke-width="1.3" stroke-opacity=".85"/>{extra}</svg>'
# variants: (name, left%, right%, bottom%, height%, svg)
dots='<circle cx="16" cy="31" r="2" fill="#17120f" opacity=".6"/><circle cx="284" cy="31" r="2" fill="#17120f" opacity=".6"/>'
inner='<path d="M14 11L286 12L285 50L14 51Z" fill="none" stroke="#17120f" stroke-width=".8" stroke-opacity=".45"/>'
V=[("1 كارت سادة",None),
("2 شريط تحت (متوسط)",(9,9,9,30,strip())),
("3 شريط عالي وعريض",(6,6,7,40,strip(seed=8))),
("4 شريط ملتصق بالقاع، أغمق",(5,5,5,32,strip('#cdb784',11))),
("5 شريط + خط داخلي ونقطتين",(9,9,9,34,strip(seed=5,extra=inner+dots)))]
def card(v):
    n,s=v
    if not s:return '<div class="c" style="background-image:url(faces/cream2.png)"></div>'
    l,r_,b,h,sv=s
    return f'<div class="c" style="background-image:url(faces/cream2.png)"><div style="position:absolute;left:{l}%;right:{r_}%;bottom:{b}%;height:{h}%"><div style="width:100%;height:100%">{sv.replace("<svg ","<svg style=\'width:100%;height:100%;display:block\' ")}</div></div></div>'
css=re.search(r"CSS='''(.*?)'''",open("layoutsABC.py").read(),re.S).group(1)+".g3{display:grid;grid-template-columns:repeat(3,200px);gap:14px;direction:ltr}.lab{font-size:15px;text-align:center;margin-bottom:4px}"
def board(v):return '<div class="phone"><div class="board">'+card(v)*25+'</div></div>'
h=f'<html><head><style>{css}</style></head><body><div class="row">'
for v in V[1:3]:h+=f'<div><div class="lab">{v[0]}</div>{board(v)}</div>'
h+='</div><div class="row">'
for v in V[3:]:h+=f'<div><div class="lab">{v[0]}</div>{board(v)}</div>'
h+='</div><div class="g3">'+''.join(f'<div><div class="lab">{v[0]}</div>{card(v)}</div>' for v in V)+'</div></body></html>'
open("layoutsH.html","w").write(h)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":800,"height":900},device_scale_factor=2)
    pg.goto("file:///downloads/ninocod-v3/cardfx/layoutsH.html");pg.wait_for_timeout(1000)
    pg.screenshot(path="layoutsH.png",full_page=True);b.close()
