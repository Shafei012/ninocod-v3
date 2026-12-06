src=open("layoutsJ.py").read().split("css=re.sub")[0]
exec(src)
n_,sx,sy,sw,sh_,k=V[3]
STRIP=strip(sw,sh_,**k)
def card(wpx,branch=True,op=.6):
    cw=372
    sc=.21  # crop px -> card units
    # crop height known; stem near 55% of crop height
    from PIL import Image
    iw,ih=Image.open("sakuraCrop.png").size
    bw=iw*sc;bh=ih*sc;stem=0.55*bh
    left=(cw-bw)/2;top=172-stem
    br=(f'<div style="position:absolute;left:{19/W*100:.2f}%;top:{19/H*100:.2f}%;width:{334/W*100:.2f}%;height:{192/H*100:.2f}%;overflow:hidden;border-radius:2%"><img src="sakuraCrop.png" style="position:absolute;left:{(left-19)/334*100:.2f}%;top:{(top-19)/192*100:.2f}%;width:{bw/334*100:.2f}%;mix-blend-mode:multiply;opacity:{op}"></div>' if branch else '')
    return f'<div style="position:relative;width:{wpx}px;aspect-ratio:372/230;background:url(faceNoScratch.png) 0 0/100% 100%">{br}<div style="position:absolute;left:{sx/W*100:.2f}%;top:{sy/H*100:.2f}%;width:{sw/W*100:.2f}%;height:{sh_/H*100:.2f}%">{STRIP}</div></div>'
page=f'<html><body style="margin:0;background:#1a1a1d;color:#a9a9b0;font:13px sans-serif;padding:40px"><div style="display:flex;gap:40px;align-items:flex-end"><div>{card(744)}</div><div style="display:flex;gap:26px;align-items:flex-end"><div>{card(61)}<div>61×38</div></div><div>{card(61,False)}<div>بدون غصن</div></div></div></div></body></html>'
open("sakuraCard.html","w").write(page)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pge=b.new_page(viewport={"width":1100,"height":560},device_scale_factor=2)
    pge.goto("file:///downloads/ninocod-v3/cardfx/sakuraCard.html");pge.wait_for_timeout(1000)
    pge.screenshot(path="sakuraCard.png");b.close()
