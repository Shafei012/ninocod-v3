src=open("layoutsJ.py").read().split("css=re.sub")[0]
exec(src)
m=open("mkfaces.py").read().split("import os")[0]
m=m.replace("amp=3.4","amp=AMP").replace("o=rrect(3,3,W-6,H-6,13,amp*.8,seed)","o=rrect(8,8,W-16,H-16,13,amp*.8,seed)").replace("rim=5 ","rim=RIM ").replace("oa,ob=outline(3+rim+2,3+rim+2,W-2*(3+rim+2),H-2*(3+rim+2)","oa,ob=outline(8+rim+2,8+rim+2,W-2*(8+rim+2),H-2*(8+rim+2)").replace("+crease_lines(seed+1,nl,","+''#crease_lines(seed+1,nl,")
AMP=5.5;RIM=5
exec(m)
render_svgs([card_i("cream",3,"#d2b88a","light")])[0].save("faceNoScratch.png")
n,x,y,w,h,k=V[3]
c=f'<div style="position:relative;width:744px;aspect-ratio:372/230;background:url(faceNoScratch.png) 0 0/100% 100%"><div style="position:absolute;left:{x/W*100:.2f}%;top:{y/H*100:.2f}%;width:{w/W*100:.2f}%;height:{h/H*100:.2f}%">{strip(w,h,**k)}</div></div>'
open("noScratch.html","w").write(f'<html><body style="margin:0;background:#1a1a1d;padding:50px">{c}</body></html>')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":844,"height":560},device_scale_factor=2)
    pg.goto("file:///downloads/ninocod-v3/cardfx/noScratch.html");pg.wait_for_timeout(800)
    pg.screenshot(path="noScratch.png");b.close()
