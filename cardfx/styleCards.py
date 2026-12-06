src=open("layoutsJ.py").read().split("css=re.sub")[0]
exec(src)
n_,sx,sy,sw,sh_,k=V[3]
STRIP=strip(sw,sh_,**k)
S=[("A","retro screenprint","garden",.5,"normal","saturate(.85)"),("B","riso night","night",.42,"normal","saturate(.8)"),("C","ink black/white","comic",.4,"multiply","none")]
def card(wpx,s):
    nm,op,bl,fl=s[2],s[3],s[4],s[5]
    br=f'<div style="position:absolute;left:{19/W*100:.2f}%;top:{19/H*100:.2f}%;width:{334/W*100:.2f}%;height:{192/H*100:.2f}%;overflow:hidden;border-radius:2%"><img src="style_{nm}_s.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:{op};mix-blend-mode:{bl};filter:{fl}"></div>'
    return f'<div style="position:relative;width:{wpx}px;aspect-ratio:372/230;background:url(faceNoScratch.png) 0 0/100% 100%">{br}<div style="position:absolute;left:{sx/W*100:.2f}%;top:{sy/H*100:.2f}%;width:{sw/W*100:.2f}%;height:{sh_/H*100:.2f}%">{STRIP}</div></div>'
pg_='<html><body style="margin:0;background:#1a1a1d;color:#cfcfd4;font:600 15px sans-serif;padding:30px;direction:ltr"><div style="display:flex;flex-direction:column;gap:26px">'
for s in S:
    pg_+=f'<div style="display:flex;gap:30px;align-items:flex-end"><div><div style="margin-bottom:6px">{s[0]}) {s[1]}</div>{card(560,s)}</div><div style="display:flex;gap:16px;align-items:flex-end"><div>{card(61,s)}<div style="font-size:12px;color:#999">61×38</div></div><div>{card(122,s)}<div style="font-size:12px;color:#999">×2</div></div></div></div>'
pg_+='</div></body></html>'
open("styleCards.html","w").write(pg_)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pge=b.new_page(viewport={"width":960,"height":900},device_scale_factor=1.5)
    pge.goto("file:///downloads/ninocod-v3/cardfx/styleCards.html");pge.wait_for_timeout(1500)
    pge.screenshot(path="styleCards.png",full_page=True);b.close()
