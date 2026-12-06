base=open("wordStyles.py").read().split("T={1:")[0]
nsR={};exec(base,nsR)
nsS={};exec(base.replace("facePaper.png","smoothBase.png").replace("background:url(stripMap.png) 0 0/100% 100%;mix-blend-mode:soft-light;{mk}","background:#eadfbd;{mk}"),nsS)
from PIL import Image as _I
SZ={n:_I.open(f"inkc_{n}.png").size for n in("pine","pomegranate")}
def cardN(ns,wpx,art,word):
    h=ns['card'](wpx,1,word);i=h.index('>')+1
    lw=max(.7,wpx/372*1.5)
    outer='<div style="position:absolute;left:%.2f%%;top:%.2f%%;width:%.2f%%;height:%.2f%%;border:%.2fpx solid #1b150d;box-sizing:border-box"></div>'%(20/372*100,16/230*100,332/372*100,198/230*100,lw)
    inner='<div style="position:absolute;left:%.2f%%;top:%.2f%%;width:%.2f%%;height:%.2f%%;border:%.2fpx solid #1b150d;box-sizing:border-box"></div>'%(34/372*100,28/230*100,304/372*100,112/230*100,lw)
    bw,bh=296,112;iw,ih=SZ[art];sc=min(bw/iw,bh/ih);w_=iw*sc;h_=ih*sc;x=(372-w_)/2+6;y=84-h_/2
    img=f'<img src="inkc_{art}.png" style="position:absolute;left:{x/372*100:.2f}%;top:{y/230*100:.2f}%;width:{w_/372*100:.2f}%;mix-blend-mode:multiply;opacity:.95">'
    return h[:i]+outer+inner+img+h[i:]
import base64
def b64(p):return "data:image/png;base64,"+base64.b64encode(open(p,'rb').read()).decode()
S=[("1 كارتنا، ورق خشن (مستطيل جوه مستطيل)",lambda w:cardN(nsR,w,"pine","قلم"),"كود"),
("2 كارتنا، وش أملس (القرار القديم)",lambda w:cardN(nsS,w,"pomegranate","قلم"),"كود"),
("3 Herbarium، لوحة عينة نباتية","herbarium","Muse"),
("4 Swatch، بطاقة عينة بقلب أخضر","swatch","Muse"),
("5 Linocut، حفر خطوط عريضة","linocut","Muse"),
("6 Blueprint، مخطط أزرق","blueprint","Muse"),
("7 Sepia، حبر بني على ورق شاي","sepia","Muse"),
("8 Slate، طباشير على سبورة","slate","Muse")]
H='<html><head><style>body{margin:0;background:#1a1a1d;color:#cfcfd4;font:600 14px "Noto Sans Arabic";padding:16px}.g{display:grid;grid-template-columns:repeat(2,auto);gap:18px 30px}.i{display:flex;gap:10px;align-items:flex-end}.n{direction:rtl;font:700 16px "Noto Sans Arabic";color:#e8dcc0;margin-bottom:4px}small{font-size:10px;color:#999;display:block}img.m{display:block;border-radius:3px}</style></head><body>'+nsR['FILT']+'<div class="g">'
for t,s,src in S:
    if callable(s): big=s(380);sm=s(61)
    else:
        p=f"/downloads/muse-etch/styles/{s}.png";big=f'<img class="m" src="{b64(p)}" width="380">';sm=f'<img class="m" src="{b64(p)}" width="61">'
    H+=f'<div><div class="n">{t} ({src})</div><div class="i">{big}<div>{sm}<small>61×38</small></div></div></div>'
open("styleSheet.html","w").write(H+'</div></body></html>')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pge=b.new_page(viewport={"width":1000,"height":900},device_scale_factor=1.3)
    pge.goto("file:///downloads/ninocod-v3/cardfx/styleSheet.html");pge.wait_for_timeout(2500)
    pge.screenshot(path="styleSheet.png",full_page=True);b.close()
