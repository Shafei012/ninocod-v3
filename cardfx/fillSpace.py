src=open("layoutsJ.py").read().split("css=re.sub")[0]
exec(src)
n_,x,y,w,h,k=V[3]
STRIP=strip(w,h,**k)
def crescent(cx,cy,r,fill,extra='',idn='m'):
    # crescent: circle minus shifted circle, + small star
    return f'<defs><mask id="{idn}"><rect width="372" height="230" fill="#fff"/><circle cx="{cx+r*.42}" cy="{cy-r*.1}" r="{r*.82}" fill="#000"/></mask></defs><circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" mask="url(#{idn})" {extra}/>'
def star(cx,cy,r,fill,extra=''):
    import math
    pts=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5;rr=r if i%2==0 else r*.42
        pts.append(f"{cx+rr*math.cos(a):.1f},{cy+rr*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" {extra}/>'
def ov(inner):return f'<svg viewBox="0 0 372 230" style="position:absolute;inset:0;width:100%;height:100%" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'
# 1 object
o1=f'<img src="objs/watch.png" style="position:absolute;left:34%;width:32%;top:10%;height:46%;object-fit:contain;filter:drop-shadow(0 3px 3px rgba(0,0,0,.4))">'
# 2 wax seal corner (top-right)
seal=('<defs><filter id="ws"><feDropShadow dx="0" dy="1.6" stdDeviation="1.6" flood-opacity=".45"/></filter></defs>'
 '<circle cx="318" cy="52" r="21" fill="#7d3b30" filter="url(#ws)"/><circle cx="318" cy="52" r="21" fill="none" stroke="#5a2a22" stroke-width="1.2"/><circle cx="318" cy="52" r="15.5" fill="none" stroke="#a9604f" stroke-width=".9" stroke-opacity=".8"/>'
 +crescent(315,52,10,"#e8d3a8",idn="m2")+star(322,48,3.3,"#e8d3a8"))
# 3 index number
num=('<circle cx="326" cy="48" r="17" fill="none" stroke="#17120f" stroke-width="1.2" stroke-opacity=".8"/>'
 '<text x="326" y="55" text-anchor="middle" font-family="Cairo" font-weight="800" font-size="21" fill="#2a1e12" fill-opacity=".85">١٧</text>')
# 5 blind-embossed crescent watermark, centre of free space
emb=('<defs><filter id="e" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="-1.2" dy="-1.2" stdDeviation=".6" flood-color="#fff" flood-opacity=".9"/></filter></defs>'
 +crescent(186,85,46,"#bfa877","filter=\"url(#e)\" fill-opacity=\".42\"",idn="m5")
 +star(212,74,7,"#bfa877",'fill-opacity=".42" filter="url(#e)"'))
opts=[("1 الرمز المنقوش في الفراغ",o1,"أكبر تكلفة: يرجّع الرمز لكارت المخمّن (وهو اللي قلنا يتكشف بعد الكشف بس). يلخبط اللعبة."),
("2 ختم شمع بهلال في الركن",ov(seal),"على 61×38: نقطة حمرا حوالي 7 بكسل. تبان، بس لونها الأحمر ممكن يتفهم كإنه كارت أحمر."),
("3 رقم الكارت في الركن",ov(num),"على 61×38: الرقم حوالي 5 بكسل. مش هيتقري. بس مفيد لو في كلام صوتي."),
("4 ورق فاضي عمداً","","التكلفة صفر. الكلمة في الشريط، والفراغ كله مساحة تنفس. على الموبايل الأنضف."),
("5 اقتراحي: هلال بارز (ختم أعمى) في النص",ov(emb),"على 61×38: يبان كملمس خفيف بس، مش كعنصر. مفيش تلوث بصري ولا لون، ومش بيلخبط الأدوار.")]
def card(o,extra=''):
    return f'<div class="cd" style="background-image:url(faceNoScratch.png)">{o}<div style="position:absolute;left:{x/W*100:.2f}%;top:{y/H*100:.2f}%;width:{w/W*100:.2f}%;height:{h/H*100:.2f}%">{STRIP}</div></div>'
css='''@font-face{font-family:Cairo;src:url(file:///downloads/ninocod-v3/ui-v2/fonts/cairo-arabic.woff2);font-weight:200 1000}
body{margin:0;background:#1a1a1d;color:#ddd;font:600 16px Cairo,sans-serif;padding:24px;direction:rtl}
.g{display:grid;grid-template-columns:repeat(3,440px);gap:26px}.cd{position:relative;width:440px;aspect-ratio:372/230;background-size:100% 100%}
.l{font-size:17px;margin-bottom:6px;color:#eee}.s{font-size:13px;color:#a9a9b0;margin-top:6px;font-weight:400;line-height:1.5}
.m{margin-top:8px;display:flex;gap:10px;align-items:center}.mm{width:61px}'''
pg_=f'<html><head><style>{css}</style></head><body><div class="g">'
for l,o,s in opts:
    pg_+=f'<div><div class="l">{l}</div>{card(o)}<div class="s">{s}</div><div class="m"><div class="mm cd" style="background-image:url(faceNoScratch.png);width:61px;position:relative">{o}<div style="position:absolute;left:{x/W*100:.2f}%;top:{y/H*100:.2f}%;width:{w/W*100:.2f}%;height:{h/H*100:.2f}%">{STRIP}</div></div><span class="s" style="margin:0">نفس الكارت بحجم الموبايل (61×38)</span></div></div>'
pg_+='</div></body></html>'
open("fillSpace.html","w").write(pg_)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pge=b.new_page(viewport={"width":1450,"height":900},device_scale_factor=1.5)
    pge.goto("file:///downloads/ninocod-v3/cardfx/fillSpace.html");pge.wait_for_timeout(1000)
    pge.screenshot(path="fillSpace.png",full_page=True);b.close()
