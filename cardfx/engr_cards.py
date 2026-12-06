import math,random,colorsys
from playwright.sync_api import sync_playwright
W,H=340,230
FILL={"red":(123,31,39),"blue":(52,80,111),"black":(20,20,22),"cream":(232,220,192)}
PAPER="#f0e6cf"
def hexc(c):return "#%02x%02x%02x"%tuple(int(max(0,min(255,v))) for v in c)
def tint(c,name):
    if name=="cream":return hexc([v*0.55 for v in c])
    return hexc([v+(255-v)*0.42 for v in c])
class N:
    def __init__(s,seed):
        r=random.Random(seed);s.p=[(r.uniform(.5,2.5)*k,r.uniform(0,6.28)) for k in (1,2.3,4.1,7.7)];s.a=[1,.55,.3,.18]
    def __call__(s,t):return sum(a*math.sin(f*t+ph) for (f,ph),a in zip(s.p,s.a))
def rrect(x,y,w,h,r,amp,seed,steps=240):
    n1,n2=N(seed),N(seed+9);pts=[];per=2*(w+h)-8*r+2*math.pi*r
    for i in range(steps):
        d=per*i/steps;
        segs=[(w-2*r,"t"),(math.pi*r/2,"a1"),(h-2*r,"r"),(math.pi*r/2,"a2"),(w-2*r,"b"),(math.pi*r/2,"a3"),(h-2*r,"l"),(math.pi*r/2,"a4")]
        for L,k in segs:
            if d<=L:break
            d-=L
        if k=="t":px,py,nx,ny=x+r+d,y,0,-1
        elif k=="r":px,py,nx,ny=x+w,y+r+d,1,0
        elif k=="b":px,py,nx,ny=x+w-r-d,y+h,0,1
        elif k=="l":px,py,nx,ny=x,y+h-r-d,-1,0
        else:
            a=d/r;c={"a1":(x+w-r,y+r,-math.pi/2),"a2":(x+w-r,y+h-r,0),"a3":(x+r,y+h-r,math.pi/2),"a4":(x+r,y+r,math.pi)}[k]
            th=c[2]+a;px,py=c[0]+r*math.cos(th),c[1]+r*math.sin(th);nx,ny=math.cos(th),math.sin(th)
        t=i/steps*6.283;o=amp*(n1(t*3)*.75+n2(t*5)*.25)
        pts.append((px+nx*o,py+ny*o))
    return "M"+"L".join(f"{a:.1f} {b:.1f}" for a,b in pts)+"Z"
def wl(x1,y1,x2,y2,amp,seed,steps=14):
    n=N(seed);pts=[]
    for i in range(steps+1):
        t=i/steps;x=x1+(x2-x1)*t;y=y1+(y2-y1)*t;ny=(x2-x1);nx=-(y2-y1);L=math.hypot(nx,ny) or 1
        o=amp*n(t*5);pts.append((x+nx/L*o,y+ny/L*o))
    return "M"+"L".join(f"{a:.1f} {b:.1f}" for a,b in pts)
def pattern(kind,c,name,seed):
    col=tint(c,name);r=random.Random(seed);out=[]
    if kind=="E":  # crosshatch engraved, denser at edges
        sp=3.4
        for d in range(-H,W+H,int(sp*1.4) or 3):
            out.append(f'<path d="{wl(d,0,d+H,H,0.9,seed+d)}" stroke="{col}" stroke-width=".55" fill="none" opacity=".3"/>')
        for d in range(-H,W+H,int(sp*2.2)):
            out.append(f'<path d="{wl(d+H,0,d,H,0.9,seed+d+7)}" stroke="{col}" stroke-width=".5" fill="none" opacity=".3"/>')
        return "".join(out),"vig"
    if kind=="F":  # guilloche waves lattice
        for k in range(0,H+30,4):
            ph=k*.18
            pts="L".join(f"{x} {k+6*math.sin(x*.045+ph)+3*math.sin(x*.11-ph*1.7):.1f}" for x in range(-10,W+12,5))
            out.append(f'<path d="M{pts}" stroke="{col}" stroke-width=".6" fill="none" opacity=".55"/>')
            pts2="L".join(f"{x} {k+6*math.sin(x*.045-ph+1.8)+3*math.sin(x*.11+ph):.1f}" for x in range(-10,W+12,5))
            out.append(f'<path d="M{pts2}" stroke="{col}" stroke-width=".5" fill="none" opacity=".4"/>')
        return "".join(out),"soft"
    if kind=="G":  # banknote ruled lines with swelling
        for k in range(-4,H+6,3):
            pts="L".join(f"{x} {k+2.2*math.sin(x*.02+k*.07):.1f}" for x in range(-6,W+8,6))
            sw=.45+.35*(1+math.sin(k*.11))/2
            out.append(f'<path d="M{pts}" stroke="{col}" stroke-width="{sw:.2f}" fill="none" opacity=".5"/>')
        return "".join(out),"vig"
    if kind=="H":  # shaded edge band hatch (like etched shadow), clean centre
        for d in range(-H,W+H,3):
            out.append(f'<path d="{wl(d,0,d+H*0.9,H,0.8,seed+d)}" stroke="{col}" stroke-width=".6" fill="none" opacity=".75"/>')
        return "".join(out),"band"
def card(kind,name,seed=3):
    c=FILL[name];f=hexc(c);ink="#17120f"
    ix,iy=15,15
    outer=rrect(3,3,W-6,H-6,15,1.0,seed)
    outer2=rrect(3.5,3.2,W-7,H-6.5,15,1.2,seed+5)
    inner=rrect(ix,iy,W-2*ix,H-2*iy,8,0.9,seed+2)
    inner2=rrect(ix+1.2,iy+1.0,W-2*ix-2.4,H-2*iy-2,8,1.1,seed+11)
    pat,mode=pattern(kind,c,name,seed)
    # vignette masks
    if mode=="vig":mk='<radialGradient id="g"><stop offset=".35" stop-color="#000"/><stop offset="1" stop-color="#fff"/></radialGradient><rect width="340" height="230" fill="url(#g)"/>'
    elif mode=="soft":mk='<rect width="340" height="230" fill="#fff" opacity=".85"/>'
    else:mk=f'<rect width="340" height="230" fill="#fff"/><path d="{rrect(ix+34,iy+30,W-2*ix-68,H-2*iy-60,20,4,seed+3)}" fill="#000" filter="url(#bl)"/>'
    corner=""
    if kind in("F","G"):
        for (x,y,sx,sy) in ((ix+5,iy+5,1,1),(W-ix-5,iy+5,-1,1),(ix+5,H-iy-5,1,-1),(W-ix-5,H-iy-5,-1,-1)):
            corner+=f'<path transform="translate({x} {y}) scale({sx} {sy})" d="M0 22V8Q0 0 8 0H22M5 22V11Q5 5 11 5H22" fill="none" stroke="{PAPER}" stroke-width=".9" opacity=".75"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>
<filter id="sh" x="-10%" y="-10%" width="120%" height="125%"><feDropShadow dx="0" dy="3" stdDeviation="3.5" flood-color="#000" flood-opacity=".55"/></filter>
<filter id="bl"><feGaussianBlur stdDeviation="7"/></filter>
<clipPath id="cp"><path d="{inner}"/></clipPath><mask id="mk">{mk}</mask>
<filter id="pp"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="{seed}"/><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .36  0 0 0 0 .2  0 0 0 .22 0"/><feComposite in2="SourceGraphic" operator="in"/></filter></defs>
<path d="{outer}" fill="{PAPER}" filter="url(#sh)"/>
<path d="{outer}" fill="#fff" filter="url(#pp)" opacity="1"/>
<path d="{outer}" fill="none" stroke="#b9a984" stroke-width=".9"/><path d="{outer2}" fill="none" stroke="#c9ba98" stroke-width=".6"/>
<path d="{inner}" fill="{f}"/>
<g clip-path="url(#cp)"><g mask="url(#mk)">{pat}</g></g>
{corner}
<path d="{inner}" fill="none" stroke="{ink}" stroke-width="1.5" stroke-opacity=".85"/><path d="{inner2}" fill="none" stroke="{ink}" stroke-width=".6" stroke-opacity=".75"/>
</svg>'''
D=[("E","Cross-hatch engraving","wavy hatch lines, denser at the edges"),("F","Guilloche waves","banknote-style woven wave lattice + corner rules"),("G","Ruled engraving","fine swelling ruled lines + corner rules"),("H","Edge-shade hatch","hatch only in a band along the edge, clean centre")]
html='<body style="margin:0;background:#1a1a1d;font:600 20px sans-serif;color:#ddd;padding:20px">'
for k,t,s in D:
    html+=f'<div style="display:flex;align-items:center;gap:18px;margin-bottom:20px"><div style="width:230px">{k}  {t}<div style="font-weight:400;font-size:14px;color:#9a9a9f;margin-top:6px">{s}</div></div>'
    for i,n in enumerate(FILL): html+=f'<div>{card(k,n,seed=3+i*5)}</div>'
    html+='</div>'
open("engr_cards.html","w").write(html)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":1700,"height":1000},device_scale_factor=2)
    pg.goto("file:///downloads/ninocod-v3/cardfx/engr_cards.html");pg.wait_for_timeout(600)
    pg.screenshot(path="engr-card-designs.png",full_page=True);b.close()
