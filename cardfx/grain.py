src=open("layoutsJ.py").read().split("css=re.sub")[0]
exec(src)
n_,x,y,w,h,k=V[3]
STRIP=strip(w,h,**k)
noise='<svg width="0" height="0" style="position:absolute"><filter id="g" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="3" seed="7" result="t"/><feColorMatrix in="t" values="0 0 0 0 .38  0 0 0 0 .30  0 0 0 0 .17  0 0 0 .55 -.12"/></filter><filter id="f" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".02 .035" numOctaves="2" seed="11" result="t"/><feColorMatrix in="t" values="0 0 0 0 .45  0 0 0 0 .36  0 0 0 0 .2  0 0 0 .5 -.16"/></filter></svg>'
def card(wpx,grain=True):
    g=(f'<div style="position:absolute;inset:0;-webkit-mask:url(faceNoScratch.png) 0 0/100% 100%;mask:url(faceNoScratch.png) 0 0/100% 100%"><svg width="100%" height="100%" style="display:block"><rect width="100%" height="100%" filter="url(#f)" opacity=".18"/><rect width="100%" height="100%" filter="url(#g)" opacity=".4"/></svg></div>' if grain else '')
    return f'<div style="position:relative;width:{wpx}px;aspect-ratio:372/230;background:url(faceNoScratch.png) 0 0/100% 100%">{g}<div style="position:absolute;left:{x/W*100:.2f}%;top:{y/H*100:.2f}%;width:{w/W*100:.2f}%;height:{h/H*100:.2f}%">{STRIP}</div></div>'
page=f'''<html><head><style>body{{margin:0;background:#1a1a1d;color:#ddd;font:600 15px sans-serif;padding:40px}}.r{{display:flex;gap:40px;align-items:flex-end}}.s{{font-size:13px;color:#a9a9b0;margin-top:6px}}</style></head><body>{noise}<div class="r"><div>{card(744)}<div class="s">كبير مع ملمس ورق خفيف</div></div><div><div style="display:flex;gap:30px;align-items:flex-end"><div>{card(61)}<div class="s">61×38 مع الملمس</div></div><div>{card(61,False)}<div class="s">61×38 بدون</div></div></div></div></div></body></html>'''
open("grain.html","w").write(page)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pge=b.new_page(viewport={"width":1000,"height":560},device_scale_factor=2)
    pge.goto("file:///downloads/ninocod-v3/cardfx/grain.html");pge.wait_for_timeout(1000)
    pge.screenshot(path="grain.png");b.close()
