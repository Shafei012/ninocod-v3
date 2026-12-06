import math,random,io,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
from scipy import ndimage as ndi
from playwright.sync_api import sync_playwright
from cbase import *
S=2;CW,CH=W*S,H*S
COLS=["red","blue","black","cream"]
INKC=(23,18,15);PAP=(240,230,208)
def build_obj(f):
    g=np.asarray(Image.open(f"/downloads/muse-etch/{f}.png").convert("L").resize((1000,1000),Image.LANCZOS)).astype(float)
    lab,n=ndi.label(g>235)
    edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    obj=~np.isin(lab,list(edge));obj=ndi.binary_opening(obj,iterations=1)
    l2,k=ndi.label(obj)
    if k>1:
        sz=ndi.sum(obj,l2,range(1,k+1));obj=l2==(1+int(np.argmax(sz)))
    obj=ndi.binary_closing(obj,iterations=3)
    ma=np.asarray(Image.fromarray((obj*255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.0)))
    ys,xs=np.where(ma>40);bb=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
    t=np.clip((np.clip(g/255,0,1)-0.1)/0.85,0,1)[...,None]
    col=(np.array((24,18,15))*(1-t)+np.array((251,247,236))*t).astype("uint8")
    return Image.fromarray(np.dstack([col,ma]),"RGBA").crop(bb)
def put(card,obj,box):  # box=(x0,y0,x1,y1) in px
    bw,bh=box[2]-box[0],box[3]-box[1];s=min(bw/obj.width,bh/obj.height)
    r=obj.resize((int(obj.width*s),int(obj.height*s)),Image.LANCZOS)
    cx,cy=(box[0]+box[2])//2,(box[1]+box[3])//2
    sh=Image.new("RGBA",card.size,(0,0,0,0));a=r.split()[3].point(lambda v:int(v*.45))
    sh.paste(Image.new("RGBA",r.size,(0,0,0,255)),(cx-r.width//2+3,cy-r.height//2+5),a);sh=sh.filter(ImageFilter.GaussianBlur(3))
    card.alpha_composite(sh);card.alpha_composite(r,(cx-r.width//2,cy-r.height//2))
def frame_card(fr,color,seed):
    im=Image.open(f"/tmp/et/{fr}.png").convert("L");g=np.asarray(im).astype(float)
    wh=g>235;lab,n=ndi.label(wh)
    edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    outside=np.isin(lab,list(edge));rest=wh&~outside
    l2,k=ndi.label(rest);sz=ndi.sum(rest,l2,range(1,k+1));hole=l2==(1+int(np.argmax(sz)))
    hole=ndi.binary_erosion(hole,iterations=2)
    ys,xs=np.where(~outside);bb=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
    t=np.clip(g/255,0,1)[...,None]
    rgb=(np.array(INKC)*(1-t)+np.array(PAP)*t)
    fc=np.array(FILL[color],float)
    rgb=np.where(hole[...,None],fc,rgb)
    alpha=np.where(outside,0,255).astype("uint8")
    a=Image.fromarray(alpha).filter(ImageFilter.GaussianBlur(1.2))
    img=Image.fromarray(rgb.astype("uint8"),"RGB").convert("RGBA");img.putalpha(a)
    img=img.crop(bb);hl=Image.fromarray((hole*255).astype("uint8")).crop(bb)
    tw=CW-16;s=tw/img.width;th=int(img.height*s)
    if th>CH-16:s=(CH-16)/img.height;tw=int(img.width*s);th=CH-16
    img=img.resize((int(img.width*s),int(img.height*s)),Image.LANCZOS);hl=hl.resize(img.size,Image.NEAREST)
    ys,xs=np.where(np.asarray(hl)>0);hb=(xs.min(),ys.min(),xs.max(),ys.max())
    card=Image.new("RGBA",(CW,CH),(0,0,0,0));ox,oy=(CW-img.width)//2,(CH-img.height)//2
    sh=Image.new("RGBA",(CW,CH),(0,0,0,0));sh.paste((0,0,0,150),(ox,oy+6),img.split()[3]);sh=sh.filter(ImageFilter.GaussianBlur(6))
    card.alpha_composite(sh);card.alpha_composite(img,(ox,oy))
    # inner shadow at top of hole edge
    return card,(ox+hb[0]+22,oy+hb[1]+18,ox+hb[2]-22,oy+hb[3]-18)

def lt(c,k):return hexc([v+(255-v)*k for v in c])
def dk(c,k):return hexc([v*k for v in c])
def lino_svg(color,seed):
    c=FILL[color];f=hexc(c);col=lt(c,.4) if color!="cream" else dk(c,.6);r=random.Random(seed);o=[]
    n=0
    while n<150:
        x=r.uniform(14,W-14);y=r.uniform(14,H-14);dx=(x-W/2)/(W/2);dy=(y-H/2)/(H/2);d=math.hypot(dx,dy)
        if r.random()>min(1,max(0,(d-.55)/.35))**1.2:continue   # sparse in the centre, dense at the edges
        n+=1
        ln=r.uniform(8,22);a=r.choice([-.5,-.45,-.4,2.6])+r.uniform(-.2,.2);wd=r.uniform(1,2.6)*(.6+.6*d)
        x2=x+ln*math.cos(a);y2=y+ln*math.sin(a);mx,my=(x+x2)/2,(y+y2)/2;nx,ny=-math.sin(a),math.cos(a)
        o.append(f'<path d="M{x:.1f} {y:.1f}Q{mx+nx*wd:.1f} {my+ny*wd:.1f} {x2:.1f} {y2:.1f}Q{mx-nx*wd*.5:.1f} {my-ny*wd*.5:.1f} {x:.1f} {y:.1f}Z" fill="{col}" opacity=".78"/>')
    outer=rrect(3,3,W-6,H-6,15,1.8,seed);inner=rrect(13,13,W-26,H-26,6,2,seed+2)
    ring=rrect(24,24,W-48,H-48,4,3.5,seed+6);ring2=rrect(13,13,W-26,H-26,6,3.2,seed+4)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs><filter id="sh" x="-10%" y="-10%" width="120%" height="125%"><feDropShadow dx="0" dy="3" stdDeviation="3.5" flood-color="#000" flood-opacity=".55"/></filter><clipPath id="ci"><path d="{inner}"/></clipPath><filter id="pp"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="{seed}"/><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .36  0 0 0 0 .2  0 0 0 .22 0"/><feComposite in2="SourceGraphic" operator="in"/></filter></defs>
<path d="{outer}" fill="{PAPER}" filter="url(#sh)"/><path d="{outer}" fill="#fff" filter="url(#pp)"/><path d="{outer}" fill="none" stroke="#b9a984" stroke-width=".9"/>
<path d="{inner}" fill="{f}"/><g clip-path="url(#ci)">{"".join(o)}</g>
<path d="{ring}" fill="none" stroke="{INK}" stroke-width="3"/><path d="{ring2}" fill="none" stroke="{INK}" stroke-width="2"/></svg>'''
INK="#17120f"
def render_svgs(svgs):
    out=[]
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={"width":W,"height":H},device_scale_factor=S)
        for sv in svgs:
            pg.set_content(f'<body style="margin:0;background:transparent">{sv}</body>');pg.wait_for_timeout(150)
            out.append(Image.open(io.BytesIO(pg.screenshot(omit_background=True))).convert("RGBA"))
        b.close()
    return out
OBJ=["watch","key","raven","hourglass","compass","magnifier","pen","lantern"]
objs={n:build_obj(n) for n in OBJ}
def sheet(shift,name):
    rows=[("M Linocut","lino"),("O1 Baroque frame","fr1"),("O2 Gothic frame","fr4")]
    lf=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",26)
    lm=render_svgs([lino_svg(c,3+5*i) for i,c in enumerate(COLS)])
    Sh=Image.new("RGB",(330+4*(CW+16),len(rows)*(CH+20)+20),"#1a1a1d");d=ImageDraw.Draw(Sh)
    for ri,(t,k) in enumerate(rows):
        y=20+ri*(CH+20);d.text((14,y+CH//2-14),t,fill="#ddd",font=lf)
        for ci,c in enumerate(COLS):
            if k=="lino":card=lm[ci].copy();box=(int(CW*.22),int(CH*.22),int(CW*.78),int(CH*.78))
            else:card,box=frame_card(k,c,3+5*ci)
            put(card,objs[OBJ[(ci+shift)%len(OBJ)]],box)
            Sh.paste(card,(330+ci*(CW+16),y),card)
    Sh.save(name);print(name,Sh.size)
sheet(0,"final-cards-a.png");sheet(4,"final-cards-b.png")
