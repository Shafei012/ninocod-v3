src=open("layoutsJ.py").read().split("css=re.sub")[0]
exec(src)
m=open("mkfaces.py").read().split("import os")[0]
m=m.replace("amp=3.4","amp=AMP").replace("o=rrect(3,3,W-6,H-6,13,amp*.8,seed)","o=rrect(8,8,W-16,H-16,13,amp*.8,seed)").replace("rim=5 ","rim=RIM ").replace("oa,ob=outline(3+rim+2,3+rim+2,W-2*(3+rim+2),H-2*(3+rim+2),8,amp*.6,seed+2,.7,1.9)","oa,ob=outline(8+rim+2,8+rim+2,W-2*(8+rim+2),H-2*(8+rim+2),8,.25,seed+2,1.4,1.5)").replace("dots_=dots(seed,","dots_=''#(").replace('"#6a5a3a",9)','"#6a5a3a",9)')
AMP=5.5;RIM=5
exec(m)
render_svgs([card_i("cream",3,"#d2b88a","none")])[0].save("faceClean.png")
x,y,w,h=30,146,312,58
d=wob(w,h,.4,5,r=10,step=2)
d2=wob(w-10,h-10,.25,9,r=8,step=2)
sv=f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:100%;display:block;overflow:visible"><defs><filter id="s" x="-10%" y="-20%" width="120%" height="150%"><feDropShadow dx="0" dy="1.5" stdDeviation="1.4" flood-opacity=".4"/></filter></defs><rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="10" fill="#dcc999" filter="url(#s)"/><rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="10" fill="none" stroke="#17120f" stroke-width="1.3" stroke-opacity=".85"/><rect x="6.5" y="6.5" width="{w-13}" height="{h-13}" rx="6" fill="none" stroke="#17120f" stroke="#17120f" stroke-width=".8" stroke-opacity=".4"/></svg>'
c=f'<div style="position:relative;width:744px;aspect-ratio:372/230;background:url(faceClean.png) 0 0/100% 100%"><div style="position:absolute;left:{x/W*100:.2f}%;top:{y/H*100:.2f}%;width:{w/W*100:.2f}%;height:{h/H*100:.2f}%">{sv}</div></div>'
open("cleanCard.html","w").write(f'<html><body style="margin:0;background:#1a1a1d;padding:50px">{c}</body></html>')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":844,"height":560},device_scale_factor=2)
    pg.goto("file:///downloads/ninocod-v3/cardfx/cleanCard.html");pg.wait_for_timeout(800)
    pg.screenshot(path="cleanCard.png");b.close()
