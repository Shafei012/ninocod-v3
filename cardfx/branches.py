import random,math
src=open("layoutsJ.py").read().split("css=re.sub")[0]
exec(src)
n_,sx,sy,sw,sh_,k=V[3]
STRIP=strip(sw,sh_,**k)
INK="#4d402b"
def blossom(x,y,r,rot,rnd):
    s=''
    for i in range(5):
        a=rot+i*2*math.pi/5
        px,py=x+math.cos(a)*r*.62,y+math.sin(a)*r*.62
        s+=f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{r*.58:.1f}" ry="{r*.46:.1f}" transform="rotate({math.degrees(a):.0f} {px:.1f} {py:.1f})" fill="#f6eed8" stroke="{INK}" stroke-width=".55" stroke-opacity=".7"/>'
    s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*.2:.1f}" fill="{INK}" fill-opacity=".7"/>'
    for i in range(4):
        a=rnd.uniform(0,6.28);s+=f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+math.cos(a)*r*.5:.1f}" y2="{y+math.sin(a)*r*.5:.1f}" stroke="{INK}" stroke-width=".4" stroke-opacity=".7"/>'
    return s
def leaf(x,y,ang,L):
    a=math.radians(ang);ex,ey=x+math.cos(a)*L,y+math.sin(a)*L;nx,ny=-math.sin(a)*L*.28,math.cos(a)*L*.28
    mx,my=(x+ex)/2,(y+ey)/2
    return f'<path d="M{x:.1f} {y:.1f}Q{mx+nx:.1f} {my+ny:.1f} {ex:.1f} {ey:.1f}Q{mx-nx:.1f} {my-ny:.1f} {x:.1f} {y:.1f}Z" fill="#8c7b57" fill-opacity=".55" stroke="{INK}" stroke-width=".5" stroke-opacity=".6"/>'
def grow(x,y,ang,L,wd,depth,rnd,out,bl,lf):
    # curved segment via a few sub-steps
    pts=[(x,y)];a=ang;steps=4;seg=L/steps
    for i in range(steps):
        a+=rnd.uniform(-14,14)
        x+=math.cos(math.radians(a))*seg;y+=math.sin(math.radians(a))*seg;pts.append((x,y))
    for i in range(steps):
        w=wd*(1-i/steps*.45)
        out.append(f'<line x1="{pts[i][0]:.1f}" y1="{pts[i][1]:.1f}" x2="{pts[i+1][0]:.1f}" y2="{pts[i+1][1]:.1f}" stroke="{INK}" stroke-width="{w:.2f}" stroke-linecap="round"/>')
    if depth<=0:
        if rnd.random()<.75:bl.append((x,y,rnd.uniform(4.5,6.5),rnd.uniform(0,6.28)))
        else:lf.append((x,y,a+rnd.uniform(-30,30),rnd.uniform(7,10)))
        return
    # continue + side twigs
    grow(x,y,a+rnd.uniform(-10,10),L*.8,wd*.7,depth-1,rnd,out,bl,lf)
    for _ in range(rnd.choice([1,2])):
        mx,my=pts[rnd.randint(1,3)]
        grow(mx,my,a+rnd.choice([-1,1])*rnd.uniform(35,60),L*.55,wd*.55,depth-1,rnd,out,bl,lf)
def branch(spec,seed):
    rnd=random.Random(seed);out=[];bl=[];lf=[]
    for (x,y,ang,L,wd,d) in spec:grow(x,y,ang,L,wd,d,rnd,out,bl,lf)
    s=''.join(out)+''.join(leaf(*l) for l in lf)+''.join(blossom(b[0],b[1],b[2],b[3],rnd) for b in bl)
    return s
def layer(inner,op):
    return (f'<svg viewBox="0 0 372 230" style="position:absolute;inset:0;width:100%;height:100%" xmlns="http://www.w3.org/2000/svg"><defs><clipPath id="cp"><rect x="19" y="19" width="334" height="192" rx="8"/></clipPath></defs><g clip-path="url(#cp)" opacity="{op}">{inner}</g></svg>')
B1=branch([(14,26,34,150,2.4,2)],21)
B2=branch([(12,184,-8,110,2.6,2),(362,178,188,110,2.6,2)],33)
B3=branch([(360,50,176,110,2.2,3),(20,95,0,70,1.8,2)],14)
V3s=[("1 غصن رفيع من الركن يعدي ورا الشريط",B1,.5),("2 غصن على طول القاع، معظمه ورا الشريط وفروع وزهور على الجنبين",B2,.5),("3 غصن خفيف في الجزء العلوي والشريط فاضي",B3,.5)]
def card(wpx,inner,op):
    return f'<div style="position:relative;width:{wpx}px;aspect-ratio:372/230;background:url(faceNoScratch.png) 0 0/100% 100%">{layer(inner,op)}<div style="position:absolute;left:{sx/W*100:.2f}%;top:{sy/H*100:.2f}%;width:{sw/W*100:.2f}%;height:{sh_/H*100:.2f}%">{STRIP}</div></div>'
page='<html><head><style>body{margin:0;background:#1a1a1d;color:#ddd;font:600 16px Cairo,sans-serif;padding:30px;direction:rtl}.g{display:grid;grid-template-columns:repeat(3,430px);gap:26px}.l{margin-bottom:6px}.m{margin-top:10px;display:flex;gap:10px;align-items:center;font-size:13px;color:#a9a9b0}</style></head><body><div class="g">'
for l,b,o in V3s:
    page+=f'<div><div class="l">{l}</div>{card(430,b,o)}<div class="m">{card(61,b,o)}<span>61×38</span></div></div>'
page+='</div></body></html>'
open("branches.html","w").write(page)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pge=b.new_page(viewport={"width":1440,"height":520},device_scale_factor=1.5)
    pge.goto("file:///downloads/ninocod-v3/cardfx/branches.html");pge.wait_for_timeout(1000)
    pge.screenshot(path="branches.png",full_page=True);b.close()
