import math,random,io,sys,os,base64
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


INK="#17120f"
def hdr(seed,extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs><filter id="sh" x="-10%" y="-10%" width="120%" height="125%"><feDropShadow dx="0" dy="3" stdDeviation="3.5" flood-color="#000" flood-opacity=".5"/></filter><filter id="pp"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="{seed}"/><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .36  0 0 0 0 .2  0 0 0 .18 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>{extra}</defs>'
def P(color,seed):  # cream rim, flat face, one thin wobbly ink line
    f=hexc(FILL[color]);o=rrect(3,3,W-6,H-6,15,2.4,seed);i=rrect(15,15,W-30,H-30,8,2.2,seed+2)
    return hdr(seed)+f'<path d="{o}" fill="{rimc}" filter="url(#sh)"/><path d="{o}" fill="#fff" filter="url(#pp)"/><path d="{i}" fill="{f}"/><path d="{i}" fill="none" stroke="{INK}" stroke-width="1.3" stroke-opacity=".85"/></svg>'
def Q(color,seed):  # no rim: coloured card, rough hand-cut edge, thin light keyline inside
    f=hexc(FILL[color]);o=rrect(4,4,W-8,H-8,14,3.2,seed);i=rrect(13,13,W-26,H-26,8,2.4,seed+3)
    kc="#e8dcc0" if color!="cream" else "#4a3f2c";ed="#17120f" if color!="black" else "#e8dcc0"
    return hdr(seed)+f'<path d="{o}" fill="{f}" filter="url(#sh)"/><path d="{o}" fill="none" stroke="{ed}" stroke-width="1.4"/><path d="{i}" fill="none" stroke="{kc}" stroke-width="1" stroke-opacity=".8"/></svg>'
def R(color,seed):  # cream rim, flat face, 4 tiny corner ticks
    f=hexc(FILL[color]);o=rrect(3,3,W-6,H-6,15,1.8,seed);i=rrect(14,14,W-28,H-28,8,1.6,seed+2)
    kc="#e8dcc0" if color!="cream" else "#4a3f2c";c=""
    for (x,y,sx,sy) in ((24,24,1,1),(W-24,24,-1,1),(24,H-24,1,-1),(W-24,H-24,-1,-1)):
        c+=f'<path transform="translate({x} {y}) scale({sx} {sy})" d="M0 9Q0 0 9 0" fill="none" stroke="{kc}" stroke-width="1.2" stroke-linecap="round"/>'
    return hdr(seed)+f'<path d="{o}" fill="{rimc}" filter="url(#sh)"/><path d="{o}" fill="#fff" filter="url(#pp)"/><path d="{i}" fill="{f}"/><path d="{i}" fill="none" stroke="{INK}" stroke-width="1" stroke-opacity=".7"/>{c}</svg>'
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

def crease_lines(seed,n,dark,light,x0,y0,x1,y1):
    r=random.Random(seed);s=""
    for _ in range(n):
        x=r.uniform(x0,x1);y=r.uniform(y0,y1);Ln=r.uniform(50,130);a=r.uniform(0,6.28)
        pts=[]
        for i in range(9):
            t=i/8;pts.append((x+math.cos(a)*Ln*t+r.uniform(-1.5,1.5)+4*math.sin(t*5+seed),y+math.sin(a)*Ln*t+r.uniform(-1.5,1.5)))
        d="M"+"L".join(f"{p[0]:.1f} {p[1]:.1f}" for p in pts)
        s+=f'<path d="{d}" stroke="{dark}" stroke-width="1.1" fill="none" opacity=".28" filter="url(#sf)"/><path d="{d}" transform="translate(1.1 1.1)" stroke="{light}" stroke-width=".9" fill="none" opacity=".22" filter="url(#sf)"/>'
    return s
MARKS_LIGHT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"assets","card-weathering-light.png")
MARKS_DARK=os.path.join(os.path.dirname(os.path.abspath(__file__)),"assets","card-weathering-dark.png")
_B64={}
def b64png(p):
    if p not in _B64:
        with open(p,"rb") as fh: _B64[p]=base64.b64encode(fh.read()).decode()
    return _B64[p]

def card_i(color,seed,rimc=None,mode='full',marks='asset',only_marks=False):
    """The card face. The weathering - grain, creases, dots - comes from
    assets/card-weathering-{light,dark}.png, baked by mkweathering.py. marks='code' draws it inline
    instead; only_marks=True returns just that layer on transparency, which is how it is baked."""
    rimc=rimc or PAPER
    c=FILL[color];f=hexc(c);amp=3.4
    rim=5   # thinner cream frame
    o=rrect(3,3,W-6,H-6,13,amp*.8,seed)
    oa,ob=outline(3+rim+2,3+rim+2,W-2*(3+rim+2),H-2*(3+rim+2),8,amp*.6,seed+2,.7,1.9)
    lc="#17120f" if rimc not in ("#2a2623",) else "#e8dcc0"
    dots_=dots(seed,"#efe3c8" if color!="cream" else "#6a5a3a",9)
    if mode=='none': wrk=''
    else:
        k=1 if mode=='full' else .45;nl=6 if mode=='full' else 3
        wrk=f'<rect width="{W}" height="{H}" fill="#000" filter="url(#wr)" opacity="{.62*k:.2f}"/><rect width="{W}" height="{H}" fill="#fff" filter="url(#wl)" opacity="{(.3 if color!="cream" else .45)*k:.2f}"/>'+crease_lines(seed+1,nl,"#000" if color!="black" else "#000","#fff" if color!="black" else "#bbb",10,10,W-10,H-10)
    code=wrk+dots_
    if marks=='asset' and not only_marks:
        layer=f'<image href="data:image/png;base64,{b64png(MARKS_LIGHT if color=="cream" else MARKS_DARK)}" x="0" y="0" width="{W}" height="{H}" preserveAspectRatio="none"/>'
    else:
        layer=code
    frame='' if only_marks else f'<path d="{o}" fill="{rimc}" filter="url(#sh)"/><path d="{o}" fill="#fff" filter="url(#pp)"/><path d="{o}" fill="none" stroke="#b9a984" stroke-width=".8"/><path d="{oa}" fill="{f}"/>'
    edge='' if only_marks else f'<path d="{oa} {ob}" fill="{lc}" fill-rule="evenodd"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>
<filter id="sh" x="-10%" y="-10%" width="120%" height="125%"><feDropShadow dx="0" dy="3" stdDeviation="3.5" flood-color="#000" flood-opacity=".5"/></filter>
<filter id="sf"><feGaussianBlur stdDeviation=".5"/></filter>
<filter id="pp"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="{seed}"/><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .36  0 0 0 0 .2  0 0 0 .2 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="wr" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".011 .018" numOctaves="2" seed="{seed+4}" result="n"/><feDiffuseLighting in="n" lighting-color="#fff" surfaceScale="4"><feDistantLight azimuth="225" elevation="50"/></feDiffuseLighting><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -2.6 0 0 0 1.85"/></filter>
<filter id="wl" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".011 .018" numOctaves="2" seed="{seed+4}" result="n"/><feDiffuseLighting in="n" lighting-color="#fff" surfaceScale="4"><feDistantLight azimuth="45" elevation="50"/></feDiffuseLighting><feColorMatrix values="0 0 0 0 1  0 0 0 0 .96  0 0 0 0 .88  -2.2 0 0 0 1.5"/></filter>
<clipPath id="cl"><path d="{oa}"/></clipPath></defs>
{frame}<g clip-path="url(#cl)">{layer}</g>{edge}</svg>'''


TINT={"watch":(214,160,70),"key":(205,150,60),"raven":(90,120,170),"hourglass":(225,170,80)}
def colorize(o,tint,k):
    a=np.asarray(o).astype(float);rgb=a[...,:3]
    t=np.array(tint)/255.0
    mult=rgb*(0.55+0.45*t)*(1/ (0.55+0.45*t.mean()))  # keep brightness roughly
    # push chroma: lift saturation of the tinted result
    g=mult.mean(axis=2,keepdims=True);mult=g+(mult-g)*1.25
    out=rgb*(1-k)+np.clip(mult,0,255)*k
    return Image.fromarray(np.dstack([np.clip(out,0,255),a[...,3]]).astype("uint8"),"RGBA")
def put2(card,obj,box,shadow):
    bw,bh=box[2]-box[0],box[3]-box[1];s=min(bw/obj.width,bh/obj.height)
    r=obj.resize((int(obj.width*s),int(obj.height*s)),Image.LANCZOS)
    cx,cy=(box[0]+box[2])//2,(box[1]+box[3])//2;x0,y0=cx-r.width//2,cy-r.height//2
    if shadow:
        al=r.split()[3]
        sh=Image.new("RGBA",card.size,(0,0,0,0))
        # soft cast shadow (offset down-right)
        sh.paste(Image.new("RGBA",r.size,(0,0,0,255)),(x0+10,y0+14),al.point(lambda v:int(v*.6)));sh=sh.filter(ImageFilter.GaussianBlur(7))
        card.alpha_composite(sh)
        # tight contact shadow
        sh2=Image.new("RGBA",card.size,(0,0,0,0))
        sh2.paste(Image.new("RGBA",r.size,(0,0,0,255)),(x0+3,y0+5),al.point(lambda v:int(v*.55)));sh2=sh2.filter(ImageFilter.GaussianBlur(2))
        card.alpha_composite(sh2)
    card.alpha_composite(r,(x0,y0))
LEV=[("none",0),("subtle",.35),("medium",.7)]
def ssheet(rim,name):
    lf=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",24)
    rows=[(f"{ln}",k,sh) for ln,k in LEV for sh in (False,True)]
    Sh=Image.new("RGB",(300+4*(CW+16),len(rows)*(CH+20)+20),"#1a1a1d");d=ImageDraw.Draw(Sh)
    cards=render_svgs([card_i(c,3+5*i,rim,'light') for i,c in enumerate(COLS)])
    names=["watch","key","raven","hourglass"]
    for ri,(ln,k,sh) in enumerate(rows):
        y=20+ri*(CH+20);d.text((14,y+CH//2-30),"colour "+ln,fill="#ddd",font=lf);d.text((14,y+CH//2+4),"+ shadow" if sh else "no shadow",fill="#9a9aa0",font=lf)
        for ci in range(4):
            card=cards[ci].copy();n=names[ci];o=colorize(objs[n],TINT[n],k) if k else objs[n]
            put2(card,o,(int(CW*.17),int(CH*.16),int(CW*.83),int(CH*.84)),sh)
            Sh.paste(card,(300+ci*(CW+16),y),card)
    Sh.save(name);print(name,Sh.size)
ssheet("#d2b88a","sat-kraft.png");ssheet("#f0e6cf","sat-cream.png")
