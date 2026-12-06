import math,random
from playwright.sync_api import sync_playwright
from cbase import *
INK="#17120f"
def lt(c,k):return hexc([v+(255-v)*k for v in c])
def dk(c,k):return hexc([v*k for v in c])
def sh(): return '<filter id="sh" x="-10%" y="-10%" width="120%" height="125%"><feDropShadow dx="0" dy="3" stdDeviation="3.5" flood-color="#000" flood-opacity=".55"/></filter>'
def L(c,name):  # playing-card back: lattice + medallion + rosette corners
    f=hexc(c);col=lt(c,.5) if name!="cream" else dk(c,.55);o=[]
    for d in range(-H,W+H,9):
        o.append(f'<path d="M{d} 0L{d+H} {H}" stroke="{col}" stroke-width=".8" opacity=".7"/><path d="M{d+H} 0L{d} {H}" stroke="{col}" stroke-width=".8" opacity=".7"/>')
    for x in range(-5,W+9,18):
        for y in range(-5,H+9,18): o.append(f'<circle cx="{x+9}" cy="{y+9}" r="1.3" fill="{col}" opacity=".8"/>')
    cx,cy=W/2,H/2
    med=f'<ellipse cx="{cx}" cy="{cy}" rx="62" ry="50" fill="{f}"/><ellipse cx="{cx}" cy="{cy}" rx="62" ry="50" fill="none" stroke="{PAPER}" stroke-width="2"/><ellipse cx="{cx}" cy="{cy}" rx="56" ry="44" fill="none" stroke="{col}" stroke-width=".9"/>'
    for i in range(24):
        a=i*math.pi/12;med+=f'<circle cx="{cx+59*math.cos(a):.1f}" cy="{cy+47*math.sin(a):.1f}" r="1.6" fill="{PAPER}"/>'
    return f'<rect x="12" y="12" width="{W-24}" height="{H-24}" rx="6" fill="{f}"/><g clip-path="url(#ci)">{"".join(o)}</g>{med}<rect x="12" y="12" width="{W-24}" height="{H-24}" rx="6" fill="none" stroke="{PAPER}" stroke-width="2.2"/><rect x="19" y="19" width="{W-38}" height="{H-38}" rx="3" fill="none" stroke="{col}" stroke-width=".8"/>'
def M(c,name,seed):  # linocut: carved gouge marks, bold rough border
    f=hexc(c);col=lt(c,.4) if name!="cream" else dk(c,.6);r=random.Random(seed);o=[f'<rect width="{W}" height="{H}" fill="{f}"/>']
    for _ in range(170):
        x=r.uniform(-5,W);y=r.uniform(-5,H);ln=r.uniform(8,26);a=r.choice([-.5,-.45,-.4,2.6])+r.uniform(-.2,.2);wd=r.uniform(1,2.8)
        x2=x+ln*math.cos(a);y2=y+ln*math.sin(a);mx,my=(x+x2)/2,(y+y2)/2
        nx,ny=-math.sin(a),math.cos(a)
        o.append(f'<path d="M{x:.1f} {y:.1f}Q{mx+nx*wd:.1f} {my+ny*wd:.1f} {x2:.1f} {y2:.1f}Q{mx-nx*wd*.5:.1f} {my-ny*wd*.5:.1f} {x:.1f} {y:.1f}Z" fill="{col}" opacity=".75"/>')
    # thick carved border band
    ring=rrect(13,13,W-26,H-26,6,3.2,seed+4)+" "+rrect(24,24,W-48,H-48,4,3.5,seed+6)
    return f'<g clip-path="url(#ci)">{"".join(o)}</g><path d="{ring}" fill="{f}" fill-rule="evenodd" opacity="1"/><path d="{ring}" fill="{INK}" fill-opacity=".0"/><path d="{rrect(24,24,W-48,H-48,4,3.5,seed+6)}" fill="none" stroke="{INK}" stroke-width="3"/><path d="{rrect(13,13,W-26,H-26,6,3.2,seed+4)}" fill="none" stroke="{INK}" stroke-width="2"/>'
def N_(c,name,seed):  # woodcut sunburst rays from the centre, empty hub
    f=hexc(c);col=lt(c,.38) if name!="cream" else dk(c,.6);cx,cy=W/2,H/2;r=random.Random(seed);o=[]
    for i in range(72):
        a=i*math.pi/36+r.uniform(-.02,.02);w=.03+r.uniform(0,.025);R=300
        o.append(f'<path d="M{cx+20*math.cos(a):.1f} {cy+16*math.sin(a):.1f}L{cx+R*math.cos(a-w):.1f} {cy+R*math.sin(a-w):.1f}L{cx+R*math.cos(a+w):.1f} {cy+R*math.sin(a+w):.1f}Z" fill="{col}" opacity="{.8 if i%2 else .5}"/>')
    hub=f'<ellipse cx="{cx}" cy="{cy}" rx="52" ry="42" fill="{f}"/><ellipse cx="{cx}" cy="{cy}" rx="52" ry="42" fill="none" stroke="{INK}" stroke-width="2.4"/>'
    return f'<rect width="{W}" height="{H}" fill="{f}"/><g clip-path="url(#ci)">{"".join(o)}</g>{hub}<path d="{rrect(14,14,W-28,H-28,5,2.6,seed+4)}" fill="none" stroke="{INK}" stroke-width="3"/>'
def O(c,name,seed):  # ornate engraved frame band, empty centre
    f=hexc(c);col=lt(c,.55) if name!="cream" else dk(c,.5);o=[]
    for t in range(0,4):
        # scalloped band: arcs along each side
        pass
    n=17
    for i in range(n):
        x=22+(W-44)*(i+.5)/n;rr=(W-44)/n/2
        for y,sg in ((22,1),(H-22,-1)):
            o.append(f'<path d="M{x-rr:.1f} {y}A{rr:.1f} {rr:.1f} 0 0 {1 if sg>0 else 0} {x+rr:.1f} {y}" fill="none" stroke="{col}" stroke-width="1"/><circle cx="{x:.1f}" cy="{y+sg*5}" r="1.3" fill="{col}"/>')
    m=11
    for i in range(m):
        y=22+(H-44)*(i+.5)/m;rr=(H-44)/m/2
        for x,sg in ((22,1),(W-22,-1)):
            o.append(f'<path d="M{x} {y-rr:.1f}A{rr:.1f} {rr:.1f} 0 0 {0 if sg>0 else 1} {x} {y+rr:.1f}" fill="none" stroke="{col}" stroke-width="1"/><circle cx="{x+sg*5}" cy="{y:.1f}" r="1.3" fill="{col}"/>')
    for (x,y) in ((22,22),(W-22,22),(22,H-22),(W-22,H-22)):
        for k in range(8):
            a=k*math.pi/4;o.append(f'<ellipse cx="{x+7*math.cos(a):.1f}" cy="{y+7*math.sin(a):.1f}" rx="4.5" ry="1.8" transform="rotate({k*45} {x+7*math.cos(a):.1f} {y+7*math.sin(a):.1f})" fill="none" stroke="{col}" stroke-width=".8"/>')
    inner=rrect(36,36,W-72,H-72,6,1.4,seed+9)
    return f'<rect width="{W}" height="{H}" fill="{f}"/><g clip-path="url(#ci)">{"".join(o)}</g><path d="{rrect(14,14,W-28,H-28,7,2.2,seed+1)}" fill="none" stroke="{col}" stroke-width="1.6"/><path d="{rrect(32,32,W-64,H-64,7,2,seed+5)}" fill="none" stroke="{col}" stroke-width="1.2"/><path d="{inner}" fill="none" stroke="{col}" stroke-width=".5" opacity=".6"/>'
def card(k,name,seed=3):
    c=FILL[name];outer=rrect(3,3,W-6,H-6,15,1.6,seed)
    inner=rrect(13,13,W-26,H-26,6,2,seed+2)
    body={"L":lambda:L(c,name),"M":lambda:M(c,name,seed),"N":lambda:N_(c,name,seed),"O":lambda:O(c,name,seed)}[k]()
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{sh()}<clipPath id="ci"><path d="{inner}"/></clipPath><filter id="pp"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="{seed}"/><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .36  0 0 0 0 .2  0 0 0 .22 0"/><feComposite in2="SourceGraphic" operator="in"/></filter></defs>
<path d="{outer}" fill="{PAPER}" filter="url(#sh)"/><path d="{outer}" fill="#fff" filter="url(#pp)"/><path d="{outer}" fill="none" stroke="#b9a984" stroke-width=".9"/>
{body.replace(f'<rect width="{W}" height="{H}" fill="{hexc(c)}"/>',f'<path d="{inner}" fill="{hexc(c)}"/>')}</svg>'''
D=[("L","Playing-card back","diamond lattice + dotted medallion, empty centre"),("M","Linocut","carved gouge marks + bold rough ink border"),("N","Woodcut sunburst","radiating cut rays around an empty hub"),("O","Ornate engraved frame","scalloped border band + rosette corners, plain centre")]
html='<body style="margin:0;background:#1a1a1d;font:600 20px sans-serif;color:#ddd;padding:20px">'
for k,t,s in D:
    html+=f'<div style="display:flex;align-items:center;gap:18px;margin-bottom:20px"><div style="width:230px">{k}  {t}<div style="font-weight:400;font-size:14px;color:#9a9a9f;margin-top:6px">{s}</div></div>'
    for i,n in enumerate(FILL): html+=f'<div>{card(k,n,seed=3+i*5)}</div>'
    html+='</div>'
open("dir_cards.html","w").write(html)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":1700,"height":1000},device_scale_factor=2)
    pg.goto("file:///downloads/ninocod-v3/cardfx/dir_cards.html");pg.wait_for_timeout(800)
    pg.screenshot(path="dir-card-designs.png",full_page=True);b.close()
