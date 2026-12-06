s=open("sat.py").read().split('ssheet("#d2b88a"')[0];exec(s)
FILL["cream"]=(208,182,132)
base=render_svgs([card_i("cream",3,"#f0e6cf",'none')])[0];base.save("smoothBase.png")
src=open("wordStyles.py").read()
src=src.replace("facePaper.png","smoothBase.png").replace("background:url(stripMap.png) 0 0/100% 100%;mix-blend-mode:soft-light;{mk}","background:#eadfbd;{mk}")
src=src.replace("wordStyles.html","wordArt.html").replace("wordStyles.png","wordArt.png")
src=src.split("T={1:")[0]
exec(src)
from PIL import Image as _I
SZ={n:_I.open(f"inkc_{n}.png").size for n in("olive","book","lantern")}
def cardA(wpx,art,word):
    h=card(wpx,1,word);i=h.index('>')+1
    bw,bh=290,104;iw,ih=SZ[art];sc=min(bw/iw,bh/ih);w_=iw*sc;h_=ih*sc
    x=(372-w_)/2;y=26+(bh-h_)/2
    img=f'<img src="inkc_{art}.png" style="position:absolute;left:{x/372*100:.2f}%;top:{y/230*100:.2f}%;width:{w_/372*100:.2f}%;mix-blend-mode:multiply;opacity:.8">'
    return h[:i]+img+h[i:]
TT={"olive":"1 غصن زيتون","book":"2 كتاب مفتوح وريشة","lantern":"3 فانوس على غصن"}
H='<html><head><style>body{margin:0;background:#1a1a1d;color:#cfcfd4;font:600 14px "Noto Sans Arabic";padding:20px}.r{display:flex;gap:18px;margin-bottom:14px;align-items:flex-end}.s small{font-size:10px;color:#999;display:block}</style></head><body>'+FILT
for a in TT:
    H+=f'<div style="direction:rtl;margin-bottom:4px">{TT[a]}</div><div class="r">'
    for wd in("قلم","ميكروفون"):
        H+=f'<div>{cardA(330,a,wd)}</div><div class="s">{cardA(61,a,wd)}<small>61×38</small></div>'
    H+='</div>'
open("wordArt.html","w").write(H+'</body></html>')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pge=b.new_page(viewport={"width":900,"height":800},device_scale_factor=1.5)
    pge.goto("file:///downloads/ninocod-v3/cardfx/wordArt.html");pge.wait_for_timeout(1500)
    pge.screenshot(path="wordArt.png",full_page=True);b.close()
