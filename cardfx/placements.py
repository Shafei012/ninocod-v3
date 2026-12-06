import re,urllib.parse as _u,numpy as np
from PIL import Image,ImageFilter
rng=np.random.default_rng(11)
face=Image.open("faceNoScratch.png");w,h=face.size;s_=w/372
def noise(sc):
    n=rng.standard_normal((h//sc+3,w//sc+3)).astype("float32")
    return np.asarray(Image.fromarray(n).resize((w,h),Image.BICUBIC))
bump=noise(2)*.6+noise(4)*.9+noise(9)*.8+noise(22)*.5
b8=((bump-bump.min())/(bump.max()-bump.min())*255).astype("uint8")
bump=np.asarray(Image.fromarray(b8).filter(ImageFilter.GaussianBlur(.8))).astype("float32")
gy,gx=np.gradient(bump);l=-gx-gy;l/=l.std()
G=np.clip(128+l*34+noise(2)*3,0,255).astype("uint8")
src=open("layoutsJ.py").read().split("css=re.sub")[0];exec(src)
k=V[3][5]
def one(wpx,rect):
    x,y,sw,sh=rect;S=strip(sw,sh,**k)
    m=re.sub(r'<filter.*?</filter>','',S,flags=re.S);m=re.sub(r'filter="[^"]*"','',m)
    m=m.replace('style="width:100%;height:100%;display:block;overflow:visible"',f'width="{sw}" height="{sh}"')
    fn=f"pmap_{x}_{y}_{sw}_{sh}.png"
    Image.fromarray(G).crop((int(x*s_),int(y*s_),int((x+sw)*s_),int((y+sh)*s_))).save(fn)
    mk=f"-webkit-mask-image:url('data:image/svg+xml;utf8,{_u.quote(m)}');-webkit-mask-size:100% 100%"
    pc=lambda a,b,c,d:f'left:{a/372*100:.2f}%;top:{b/230*100:.2f}%;width:{c/372*100:.2f}%;height:{d/230*100:.2f}%'
    return (f'<div style="position:absolute;{pc(x,y,sw,sh)}">{S}<div style="position:absolute;inset:0;background:url({fn}) 0 0/100% 100%;mix-blend-mode:soft-light;{mk}"></div></div>')
def card(wpx,rect):
    return f'<div style="position:relative;width:{wpx}px;aspect-ratio:372/230;background:url(facePaper.png) 0 0/100% 100%">{one(wpx,rect)}</div>'
P=[("A شريط تحت (الحالي)",(30,146,312,58),"الرمز بياخد النص العلوي: مساحة حوالي 312×115، الأكبر."),
   ("B شريط في النص",(30,86,312,58),"الرمز بينقسم لفوق/تحت، فبيتصغر أو بيتحط وراه."),
   ("C شريط فوق",(30,26,312,58),"الرمز تحت الشريط، نفس مساحة A تقريبا."),
   ("D شريط جانبي رفيع (يمين)",(290,30,52,170),"الكلمة لازم تتلف عمودي. الرمز ياخد ~250×170."),
   ("E لافتة صغيرة في الركن",(172,162,170,40),"الرمز ياخد أكبر مساحة (كل الكارت تقريبا)، بس الكلمة الطويلة ضيقة.")]
h_='<html><head><style>body{margin:0;background:#1a1a1d;color:#cfcfd4;font:600 14px Cairo,sans-serif;padding:22px}.r{display:flex;gap:22px;margin-bottom:16px;align-items:flex-end}.t{direction:rtl;margin-bottom:5px}.s small{font-size:11px;color:#999;display:block}</style></head><body>'
for t,r,n in P:
    h_+=f'<div class="r"><div><div class="t">{t}</div>{card(420,r)}</div><div class="s">{card(61,r)}<small>61×38</small></div><div class="s">{card(122,r)}<small>×2</small></div></div>'
open("placements.html","w").write(h_+'</body></html>')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pge=b.new_page(viewport={"width":780,"height":800},device_scale_factor=1.5)
    pge.goto("file:///downloads/ninocod-v3/cardfx/placements.html");pge.wait_for_timeout(1500)
    pge.screenshot(path="placements.png",full_page=True);b.close()
