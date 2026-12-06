import math,random,re
src=open("layoutsABC.py").read()
CSSX=re.search(r"CSS='''(.*?)'''",src,re.S).group(1)
OB=["watch","key","raven","hourglass","compass","magnifier","lantern","pen"]
FACE={"red":"red","blue":"blue","black":"black","neutral":"cream"}
def strip_svg():
    r=random.Random(5);w,h=300,62;pts=[]
    def side(x0,y0,x1,y1,n):
        for i in range(n):
            t=i/n;pts.append((x0+(x1-x0)*t+r.uniform(-1.3,1.3),y0+(y1-y0)*t+r.uniform(-1.3,1.3)))
    m=4;side(m+8,m,w-m-8,m+1,40);side(w-m-8,m+1,w-m,h-m-8,6);side(w-m,h-m-8,w-m-8,h-m,3)
    side(w-m-8,h-m,m+8,h-m-1,40);side(m+8,h-m-1,m,h-m-8,3);side(m,h-m-8,m+8,m,6)
    d="M"+"L".join(f"{a:.1f} {b:.1f}" for a,b in pts)+"Z"
    return f'''<svg viewBox="0 0 {w} {h}" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg"><defs><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .45 0 0 0 0 .36 0 0 0 0 .2 0 0 0 .2 0"/><feComposite in2="SourceGraphic" operator="in"/></filter><filter id="s"><feDropShadow dx="0" dy="1.5" stdDeviation="1.6" flood-opacity=".5"/></filter></defs><path d="{d}" fill="#e9dcb8" filter="url(#s)"/><path d="{d}" fill="#fff" filter="url(#n)"/><path d="{d}" fill="none" stroke="#17120f" stroke-width="1.3" stroke-opacity=".85"/></svg>'''
SV=strip_svg()
CSS=CSSX+'''
.strip{position:absolute;left:12%;right:12%;bottom:11%;height:21%}.strip svg{width:100%;height:100%;display:block}
.o2{position:absolute;left:18%;width:64%;top:10%;height:50%;object-fit:contain;filter:drop-shadow(0 2cqw 2cqw rgba(0,0,0,.45))}
.grid2{display:grid;grid-template-columns:70px repeat(4,200px);gap:10px;align-items:center;direction:ltr}
'''
def card(col,i):
    return f'<div class="c" style="background-image:url(faces/{FACE[col]}.png)"><img class="o2" src="objs/{OB[i%8]}.png"><div class="strip">{SV}</div></div>'
key=["red","blue","neutral","red","blue","black","red","neutral","blue","red","blue","neutral","red","red","blue","neutral","blue","red","blue","neutral","red","blue","neutral","red","neutral"]
rev={2:1,6:1,11:1,17:1,21:1}
def board(mode):
    out=""
    for i in range(25):
        if mode=="all" or i in rev: out+=card(key[i],i)
        else: out+=f'<div class="c" style="background-image:url(faces/cream2.png)"></div>'
    return f'<div class="phone"><div class="board">{out}</div></div>'
h=f'<html><head><style>{CSS}</style></head><body>'
h+='<div class="row"><div><div style="margin-bottom:8px;font-size:18px">لوحة المخمّن: 5 مكشوفين، الباقي ورق</div>'+board("part")+'</div><div><div style="margin-bottom:8px;font-size:18px">كلهم مكشوفين (اختبار الشكل)</div>'+board("all")+'</div></div>'
h+='<div class="grid2"><div></div>'+''.join(f'<div style="text-align:center">{n}</div>' for n in ["أحمر","أزرق","أسود","محايد"])
h+='<div></div>'+card("red",0).replace('class="c"','class="c" ')+card("blue",1)+card("black",5)+card("neutral",3)
h+='</div></body></html>'
h=h.replace('.grid .c{','.grid2 .c{').replace('.grid .c{width:200px}','')
open("layoutsStrip.html","w").write(h.replace('<style>','<style>.grid2 .c{width:200px}'))
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":1000,"height":900},device_scale_factor=2)
    pg.goto("file:///downloads/ninocod-v3/cardfx/layoutsStrip.html");pg.wait_for_timeout(1000)
    pg.screenshot(path="layoutsStrip.png",full_page=True);b.close()
