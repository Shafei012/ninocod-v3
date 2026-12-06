from playwright.sync_api import sync_playwright
WORDS=["مرساة","تفاحة","سهم","موز","سلة","شاطئ","بوصلة","قلعة","شمعة","قهوة","مدفع","سحابة","كهف","تاج","جبل","مفتاح","فانوس","نسر","ميكروفون","ساعة","سيف","السلحفاة","قمر","حصان","مطر"]
CSS='''
@font-face{font-family:Cairo;src:url(file:///downloads/ninocod-v3/fonts/cairo-arabic.woff2);font-weight:200 1000}
*{box-sizing:border-box}body{margin:0;background:#1a1a1d;color:#ddd;font:600 20px Cairo,sans-serif;padding:20px;direction:ltr}
.sec{display:flex;gap:26px;align-items:flex-start;margin-bottom:34px}.lab{width:170px;font-size:22px}.lab small{display:block;font-weight:400;font-size:13px;color:#9a9a9f;margin-top:6px}
.phone{width:360px;background:#23232a;border-radius:18px;padding:12px;direction:rtl}
.board{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
.zoom{display:flex;gap:10px;direction:rtl}.zoom .c{width:190px}
.c{position:relative;aspect-ratio:372/230;container-type:inline-size;background-size:100% 100%;background-image:url(faces/cream2.png);font-family:Cairo;direction:rtl}
.c:nth-child(5n+1){rotate:-1.1deg}.c:nth-child(5n+2){rotate:.8deg}.c:nth-child(5n+3){rotate:-.6deg}.c:nth-child(5n+4){rotate:1.2deg}.c:nth-child(5n){rotate:-.9deg}
.u{position:absolute;left:4%;right:4%;text-align:center;font-weight:800;color:#2a1e12;line-height:1.15;white-space:nowrap}
.A1 .u{top:34%}.A1 .u:after{content:"";display:block;margin:1.5cqw auto 0;width:42%;height:.7cqw;background:#6b5a3a;opacity:.55;border-radius:1cqw}
.A2 .k{position:absolute;inset:12% 10% 13% 10%;border:.9cqw solid rgba(60,44,24,.55);border-radius:3cqw 4cqw 3cqw 4.5cqw}
.A2 .u{top:34%;font-weight:900}
.A3 .u{top:34%;font-weight:900;color:#2b1d10;text-shadow:0 .7cqw 0 rgba(255,246,222,.85),0 0 1.4cqw rgba(43,29,16,.3)}
.A3 .t{position:absolute;width:9cqw;height:9cqw;border:.9cqw solid rgba(60,44,24,.5)}
.A3 .t1{top:13%;right:10%;border-left:0;border-bottom:0}.A3 .t2{bottom:14%;left:10%;border-right:0;border-top:0}
.A4 .l{position:absolute;left:11%;right:11%;top:29%;height:40%;background:#f6eed8;border:.9cqw solid rgba(40,28,14,.75);border-radius:2.5cqw 3.5cqw 2cqw 3cqw;box-shadow:0 1.2cqw 0 rgba(0,0,0,.18)}
.A4 .u{top:37%;font-weight:900}
.press .c{filter:brightness(.93);translate:0 1px}
'''
def size(w,base):
    n=len(w);return min(base,150/max(n,1))
def card(L,i,base=21):
    w=WORDS[i];fs=size(w,base if L!="A4" else 18)
    ex={"A1":"","A2":'<div class="k"></div>',"A3":'<div class="t t1"></div><div class="t t2"></div>',"A4":'<div class="l"></div>'}[L]
    return f'<div class="c {L}">{ex}<div class="u" style="font-size:{fs:.1f}cqw">{w}</div></div>'
LAB=[("A1","1 كلمة + خط","الأبسط: كلمة كبيرة وخط رفيع تحتها"),("A2","2 إطار داخلي","خط حبر رفيع حوالين الكلمة"),("A3","3 طباعة بارزة","كلمة بتأثير طباعة، وعلامات ركن صغيرة"),("A4","4 شريط ورق","كلمة جوه شريط ورق مؤطر")]
h=f'<html><head><style>{CSS}</style></head><body>'
for L,t,d in LAB:
    h+=f'<div class="sec"><div class="lab">{t}<small>{d}</small></div><div class="phone"><div class="board">'+"".join(card(L,i) for i in range(25))+'</div></div><div class="zoom">'
    h+="".join(card(L,i) for i in [0,18,21])+'</div></div>'
h+='</body></html>'
open("layoutsA.html","w").write(h)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":1500,"height":900},device_scale_factor=2)
    pg.goto("file:///downloads/ninocod-v3/cardfx/layoutsA.html");pg.wait_for_timeout(1000)
    pg.screenshot(path="layoutsA.png",full_page=True);b.close()
