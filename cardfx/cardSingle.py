src=open("layoutsJ.py").read().split("css=re.sub")[0]
exec(src)
v=V[3]
n,x,y,w,h,k=v
c=f'<div style="position:relative;width:744px;aspect-ratio:372/230;background:url(faceV4fix.png) 0 0/100% 100%"><div style="position:absolute;left:{x/W*100:.2f}%;top:{y/H*100:.2f}%;width:{w/W*100:.2f}%;height:{h/H*100:.2f}%">{strip(w,h,**k)}</div></div>'
open("cardSingle.html","w").write(f'<html><body style="margin:0;background:#1a1a1d;padding:50px 50px">{c}</body></html>')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":844,"height":560},device_scale_factor=2)
    pg.goto("file:///downloads/ninocod-v3/cardfx/cardSingle.html");pg.wait_for_timeout(800)
    pg.screenshot(path="cardSingle.png");b.close()
