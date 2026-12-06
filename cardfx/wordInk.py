src=open("wordArt.py").read().split("TT={")[0]
exec(src)
def cardP(wpx,art,word):
    h=card(wpx,1,word);i=h.index('>')+1
    bw,bh=262,96;iw,ih=SZ[art];sc=min(bw/iw,bh/ih);w_=iw*sc;h_=ih*sc
    x=(372-w_)/2;y=30+(bh-h_)/2
    fr='<div style="position:absolute;left:%.2f%%;top:%.2f%%;width:%.2f%%;height:%.2f%%;border:%.2fpx solid #2a2218;box-sizing:border-box;opacity:.85"></div>'%(34/372*100,18/230*100,304/372*100,120/230*100,max(.6,wpx/330*1.2))
    img=f'<img src="inkc_{art}.png" style="position:absolute;left:{x/372*100:.2f}%;top:{y/230*100:.2f}%;width:{w_/372*100:.2f}%;mix-blend-mode:multiply;opacity:.92">'
    return h[:i]+fr+img+h[i:]
SZ={n:_I.open(f"inkc_{n}.png").size for n in("fish","bicycle","cat","ginkgo")}
T={"fish":"1 سمكة","bicycle":"2 دراجة","cat":"3 قطة","ginkgo":"4 جنكة"}
H='<html><head><style>body{margin:0;background:#1a1a1d;color:#cfcfd4;font:600 14px "Noto Sans Arabic";padding:20px}.r{display:flex;gap:18px;margin-bottom:14px;align-items:flex-end}.s small{font-size:10px;color:#999;display:block}</style></head><body>'+FILT
for a in T:
    H+=f'<div style="direction:rtl;margin-bottom:4px">{T[a]}</div><div class="r">'
    for wd in("قلم","ميكروفون"):
        H+=f'<div>{cardP(330,a,wd)}</div><div class="s">{cardP(61,a,wd)}<small>61×38</small></div>'
    H+='</div>'
open("wordInk.html","w").write(H+'</body></html>')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pge=b.new_page(viewport={"width":900,"height":800},device_scale_factor=1.5)
    pge.goto("file:///downloads/ninocod-v3/cardfx/wordInk.html");pge.wait_for_timeout(1500)
    pge.screenshot(path="wordInk.png",full_page=True);b.close()
