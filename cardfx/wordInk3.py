import numpy as np
from PIL import Image as _I, ImageFilter
base=open("wordStyles.py").read().split("T={1:")[0]
nsR={};exec(base,nsR)
nsS={};exec(base.replace("facePaper.png","smoothBase.png").replace("background:url(stripMap.png) 0 0/100% 100%;mix-blend-mode:soft-light;{mk}","background:#eadfbd;{mk}"),nsS)
# smoothBase needed
names="pomegranate pine apple ginkgo olive".split()
for n in names:
    a=np.asarray(_I.open(f"inkc_{n}.png").convert("L")).astype(float)
    al=np.clip((215-a)/(215-110),0,1)
    al=np.asarray(_I.fromarray((al*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)))  # thicken ~1px
    im=np.zeros(a.shape+(4,),'uint8');im[...,0]=10;im[...,1]=8;im[...,2]=6;im[...,3]=al
    _I.fromarray(im,'RGBA').save(f"inkk_{n}.png")
SZ={n:_I.open(f"inkk_{n}.png").size for n in names}
def cardX(ns,wpx,art,word):
    h=ns['card'](wpx,1,word);i=h.index('>')+1
    bw,bh=282,122;iw,ih=SZ[art];sc=min(bw/iw,bh/ih);w_=iw*sc;h_=ih*sc
    x=52+(bw-w_)/2+ (16 if w_<bw else 0);y=84-h_/2
    lw=max(.7,wpx/372*1.6)
    fr='<div style="position:absolute;left:%.2f%%;top:%.2f%%;width:%.2f%%;height:%.2f%%;border:%.2fpx solid #14100a;box-sizing:border-box"></div>'%(50/372*100,32/230*100,196/372*100,102/230*100,lw)
    img=f'<img src="inkk_{art}.png" style="position:absolute;left:{x/372*100:.2f}%;top:{y/230*100:.2f}%;width:{w_/372*100:.2f}%">'
    return h[:i]+fr+img+h[i:]
FILT=nsR['FILT']
AR=dict(pomegranate="رمان",pine="صنوبر",apple="تفاح",ginkgo="جنكة",olive="زيتون")
H='<html><head><style>body{margin:0;background:#1a1a1d;color:#cfcfd4;font:600 13px "Noto Sans Arabic";padding:16px}.r{display:flex;gap:14px;align-items:flex-end;margin-bottom:14px}.n{font:700 15px "Noto Sans Arabic";color:#e8dcc0}small{font-size:10px;color:#999;display:block}</style></head><body>'+FILT+'<div style="display:flex;gap:60px;margin-bottom:6px"><div class="n" style="width:380px">ورق خشن</div><div class="n">وش أملس (القرار القديم)</div></div>'
for a in names:
    H+=f'<div class="n" style="direction:rtl;margin:2px 0">{AR[a]}</div><div class="r">'
    for ns in (nsR,nsS):
        H+=f'<div>{cardX(ns,330,a,"قلم")}</div><div>{cardX(ns,61,a,"قلم")}<small>61×38</small></div>'
    H+='</div>'
open("wordInk3.html","w").write(H+'</body></html>')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pge=b.new_page(viewport={"width":1000,"height":800},device_scale_factor=1.4)
    pge.goto("file:///downloads/ninocod-v3/cardfx/wordInk3.html");pge.wait_for_timeout(2000)
    pge.screenshot(path="wordInk3.png",full_page=True);b.close()
