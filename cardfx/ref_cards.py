import math,random
from playwright.sync_api import sync_playwright
from cbase import *
def ribbon(x,y,w,h,r,amp,seed,wmin,wmax):
    # uneven-thickness ink outline: outer wobble path + inner wobble path filled evenodd
    a=rrect(x,y,w,h,r,amp,seed);n=N(seed+40);b=rrect(x+wmax,y+wmax,w-2*wmax,h-2*wmax,max(r-wmax,2),amp,seed)
    return a,b
def outline(x,y,w,h,r,amp,seed,t0,t1,steps=300):
    n1,n2=N(seed),N(seed+9);tn=N(seed+77);pa=[];pb=[]
    base=rrect(x,y,w,h,r,0,seed,steps)
    pts=[tuple(map(float,p.split())) for p in base[1:-1].split("L")]
    cx,cy=x+w/2,y+h/2
    for i,(px,py) in enumerate(pts):
        t=i/len(pts)*6.283;o=amp*(n1(t*3)*.7+n2(t*7)*.3)
        dx,dy=px-cx,py-cy;L=math.hypot(dx,dy) or 1
        # approximate normal: radial; good enough for rounded rect
        nx,ny=dx/L,dy/L
        th=t0+(t1-t0)*(.5+.5*tn(t*2.3)/1.6);th=max(.3,th)
        pa.append((px+nx*o,py+ny*o));pb.append((px+nx*(o-th),py+ny*(o-th)))
    f=lambda P:"M"+"L".join(f"{a:.1f} {b:.1f}" for a,b in P)+"Z"
    return f(pa),f(pb)
def dots(seed,col,n=14):
    r=random.Random(seed);s=""
    for _ in range(n):
        s+=f'<circle cx="{r.uniform(20,W-20):.1f}" cy="{r.uniform(20,H-20):.1f}" r="{r.uniform(.5,1.3):.1f}" fill="{col}" opacity=".7"/>'
    return s
def creases(seed,dark,light,n=7):
    r=random.Random(seed);s=""
    for _ in range(n):
        x=r.uniform(-20,W);y=r.uniform(-20,H);L=r.uniform(60,160);a=r.uniform(0,6.28)
        pts=[(x+math.cos(a+.3*math.sin(i))*L*i/10,y+math.sin(a+.3*math.sin(i))*L*i/10+r.uniform(-2,2)) for i in range(11)]
        d="M"+"L".join(f"{p[0]:.1f} {p[1]:.1f}" for p in pts)
        s+=f'<path d="{d}" stroke="{dark}" stroke-width=".9" fill="none" opacity=".35"/><path d="{d}" transform="translate(1.2 1.2)" stroke="{light}" stroke-width=".8" fill="none" opacity=".35"/>'
    return s
def card(v,name,seed=3):
    c=FILL[name];f=hexc(c);ink="#1c1612";strong=v=="I"
    amp=4.2 if strong else 2.6
    outer=rrect(3,3,W-6,H-6,15,amp,seed);inner=rrect(16,16,W-32,H-32,8,amp*.8,seed+2)
    oa,ob=outline(16,16,W-32,H-32,8,amp*.8,seed+2,1.0 if strong else .8,3.4 if strong else 2.2)
    PAP="#e9dcc0" if strong else "#e2cfa6"
    dk=tint(c,name)
    extra=""
    if strong:
        extra=dots(seed,"#efe3c8" if name!="cream" else "#6a5a3a")
        r=random.Random(seed);
        for _ in range(7):  # loose ink dashes inside fill, like cloud lines
            x=r.uniform(30,W-70);y=r.uniform(30,H-30);extra+=f'<path d="{wl(x,y,x+r.uniform(18,50),y+r.uniform(-3,3),1.2,seed+int(x),8)}" stroke="{ink}" stroke-width=".9" fill="none" opacity=".55"/>'
        # sketchy offset edge lines on frame
        extra+=f'<path d="{rrect(8,8,W-16,H-16,12,amp*.9,seed+21)}" fill="none" stroke="#8c7a55" stroke-width=".8" opacity=".6"/>'
    else:
        extra=creases(seed,"#4a3a20","#fff6e0")
    tex=f'''<filter id="kr" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="{.035 if not strong else .6}" numOctaves="4" seed="{seed}" result="n"/><feDiffuseLighting in="n" lighting-color="#fff" surfaceScale="{3.5 if not strong else .6}"><feDistantLight azimuth="235" elevation="55"/></feDiffuseLighting><feColorMatrix values="0 0 0 0 .1  0 0 0 0 .06  0 0 0 0 0  {-2.4 if not strong else -1.5} 0 0 0 {1.75 if not strong else 1.1}"/></filter>'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>
<filter id="sh" x="-10%" y="-10%" width="120%" height="125%"><feDropShadow dx="0" dy="3" stdDeviation="3.5" flood-color="#000" flood-opacity=".55"/></filter>{tex}
<clipPath id="cp"><path d="{inner}"/></clipPath><clipPath id="co"><path d="{outer}"/></clipPath></defs>
<path d="{outer}" fill="{PAP}" filter="url(#sh)"/>
<g clip-path="url(#co)"><rect width="{W}" height="{H}" fill="#888" filter="url(#kr)" opacity="{.5 if strong else 1}"/>{creases(seed+3,"#4a3a20","#fff6e0",6) if not strong else ""}</g>
<path d="{outer}" fill="none" stroke="#8c7a55" stroke-width="1" opacity=".7"/>
<path d="{inner}" fill="{f}"/>
<g clip-path="url(#cp)"><rect width="{W}" height="{H}" fill="#888" filter="url(#kr)" opacity="{.35 if strong else .85}"/>{extra if strong else creases(seed+8,"#000","#fff",5)}</g>
<path d="{oa} {ob}" fill="{ink}" fill-rule="evenodd"/>
</svg>'''
D=[("I","Ink-illustration (ref 1)","wobbly uneven-thickness outline, loose ink dashes, dots, rough edge"),("K","Crumpled kraft (ref 2)","creased paper texture on frame + fill, soft wobble")]
html='<body style="margin:0;background:#1a1a1d;font:600 20px sans-serif;color:#ddd;padding:20px">'
for k,t,s in D:
    html+=f'<div style="display:flex;align-items:center;gap:18px;margin-bottom:20px"><div style="width:230px">{k}  {t}<div style="font-weight:400;font-size:14px;color:#9a9a9f;margin-top:6px">{s}</div></div>'
    for i,n in enumerate(FILL): html+=f'<div>{card(k,n,seed=3+i*5)}</div>'
    html+='</div>'
open("ref_cards.html","w").write(html)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":1700,"height":560},device_scale_factor=2)
    pg.goto("file:///downloads/ninocod-v3/cardfx/ref_cards.html");pg.wait_for_timeout(800)
    pg.screenshot(path="ref-card-designs.png",full_page=True);b.close()
