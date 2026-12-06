import re,urllib.parse as _u
s=open("sat.py").read().split('ssheet("#d2b88a"')[0];exec(s)
rng=np.random.default_rng(11)
w,h=CW,CH
def noise(sc):
    n=rng.standard_normal((h//sc+3,w//sc+3)).astype("float32")
    return np.asarray(Image.fromarray(n).resize((w,h),Image.BICUBIC))
bump=noise(2)*.6+noise(4)*.9+noise(9)*.8+noise(22)*.5
b8=((bump-bump.min())/(bump.max()-bump.min())*255).astype("uint8")
bump=np.asarray(Image.fromarray(b8).filter(ImageFilter.GaussianBlur(.8))).astype("float32")
gy,gx=np.gradient(bump);l=-gx-gy;l/=l.std()
G=np.clip(128+l*34+noise(2)*3,0,255).astype("uint8")
def softlight(img,amt=1.0):
    a=np.asarray(img).astype("float32");c=a[...,:3]/255;g=G[...,None]/255*1.0
    out=np.where(g<.5,c-(1-2*g)*c*(1-c),c+(2*g-1)*(np.sqrt(c)-c))
    out=c+(out-c)*amt
    return Image.fromarray(np.dstack([np.clip(out*255,0,255),a[...,3]]).astype("uint8"),"RGBA")
def paper_sym(o):
    # unify: sit in the paper's tone and take the paper bump
    a=np.asarray(o).astype("float32");rgb=a[...,:3]
    paper=np.array([236,224,196],float)
    rgb=rgb*.78+paper*.22*(rgb.mean(axis=2,keepdims=True)/255)  # warm to paper tone
    o2=Image.fromarray(np.dstack([rgb,a[...,3]]).astype("uint8"),"RGBA")
    return o2
card=render_svgs([card_i("red",3,"#f0e6cf",'light')])[0]
card=softlight(card,.9)
o=colorize(objs["watch"],TINT["watch"],.35);o=paper_sym(o)
# map symbol onto card coords then apply same bump (position-based)
layer=Image.new("RGBA",card.size,(0,0,0,0))
put2(layer,o,(int(CW*.15),int(CH*.095),int(CW*.85),int(CH*.62)),True)
# paper bump on symbol pixels only (leave shadow alone): rebuild with symbol alpha
sym_only=Image.new("RGBA",card.size,(0,0,0,0));put2(sym_only,o,(int(CW*.15),int(CH*.095),int(CW*.85),int(CH*.62)),False)
sym_t=softlight(sym_only,1.6)
# grain multiply to knock back the engraving's slick whites
ga=np.asarray(sym_t).astype("float32");gr=1+noise(1)[...,None]*.035
ga[...,:3]=np.clip(ga[...,:3]*gr,0,255)
sym_t=Image.fromarray(ga.astype("uint8"),"RGBA")
# shadow-only layer = layer minus symbol: draw shadow separately
sh=Image.new("RGBA",card.size,(0,0,0,0));put2(sh,o,(int(CW*.15),int(CH*.095),int(CW*.85),int(CH*.62)),True)
# sh includes symbol; instead composite: card + (sh) then sym_t over it
card.alpha_composite(sh);card.alpha_composite(sym_t)
card.save("pcard.png")
sx,sy,sw,sh_=30,146,312,58
ns={};exec(open('layoutsJ.py').read().split('css=re.sub')[0],ns);strip=ns['strip'];V=ns['V']
STRIP=strip(sw,sh_,**V[3][5])
m=re.sub(r'<filter.*?</filter>','',STRIP,flags=re.S);m=re.sub(r'filter="[^"]*"','',m)
m=m.replace('style="width:100%;height:100%;display:block;overflow:visible"','width="312" height="58"')
mk=f"-webkit-mask-image:url('data:image/svg+xml;utf8,{_u.quote(m)}');-webkit-mask-size:100% 100%"
pc=lambda a,b,c,d:f'left:{a/372*100:.2f}%;top:{b/230*100:.2f}%;width:{c/372*100:.2f}%;height:{d/230*100:.2f}%'
Image.fromarray(G).crop((int(sx*2),int(sy*2),int((sx+sw)*2),int((sy+sh_)*2))).save("pmapS.png")
def cd(wpx):
    return (f'<div style="position:relative;width:{wpx}px;aspect-ratio:372/230;background:url(pcard.png) 0 0/100% 100%">'
      f'<div style="position:absolute;{pc(sx,sy,sw,sh_)}">{STRIP}<div style="position:absolute;inset:0;background:url(pmapS.png) 0 0/100% 100%;mix-blend-mode:soft-light;{mk}"></div></div></div>')
open("paperSym.html","w").write(f'<html><body style="margin:0;background:#1a1a1d;padding:20px"><div style="display:flex;gap:24px;align-items:flex-end">{cd(680)}<div>{cd(61)}</div></div></body></html>')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg_=b.new_page(viewport={"width":860,"height":520},device_scale_factor=2)
    pg_.goto("file:///downloads/ninocod-v3/cardfx/paperSym.html");pg_.wait_for_timeout(1200)
    pg_.screenshot(path="paperSym.png");
    pg_.set_content(f'<body style="margin:0;background:#1a1a1d">{cd(61)}</body>');pg_.set_viewport_size({"width":61,"height":38})
    pg_.wait_for_timeout(500);pg_.screenshot(path="paperSym_61x38.png",clip={"x":0,"y":0,"width":61,"height":38});b.close()
