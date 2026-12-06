from playwright.sync_api import sync_playwright
import random
WORDS=["مرساة","تفاحة","سهم","موز","سلة","شاطئ","بوصلة","قلعة","شمعة","قهوة","مدفع","سحابة","كهف","تاج","جبل","مفتاح","فانوس","نسر","مرآة","ساعة","سيف","نهر","قمر","حصان","مطر"]
OB=["watch","key","raven","hourglass","compass","magnifier","lantern","pen"]
# board state: 25 cards; revealed colour or None
st=[None]*25
for i,c in {1:"red",4:"blue",7:"neutral",9:"red",12:"black",13:"blue",16:"red",18:"neutral",21:"blue",23:"red"}.items(): st[i]=c
FACE={"red":"red","blue":"blue","black":"black","neutral":"cream"}
CSS='''
*{box-sizing:border-box}body{margin:0;background:#1a1a1d;color:#ddd;font:600 20px Cairo,sans-serif;padding:20px;direction:ltr}
@font-face{font-family:Cairo;src:url(file:///downloads/ninocod-v3/fonts/cairo-arabic.woff2);font-weight:200 1000}
.sec{display:flex;gap:26px;align-items:flex-start;margin-bottom:34px}.lab{width:170px;font-size:22px}.lab small{display:block;font-weight:400;font-size:13px;color:#9a9a9f;margin-top:6px}
.phone{width:360px;background:#23232a;border-radius:18px;padding:12px;direction:rtl}
.board{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
.zoom{display:flex;gap:10px}.zoom .c{width:190px}
.c{position:relative;aspect-ratio:372/230;container-type:inline-size;background-size:100% 100%;font-family:Cairo}
.c .o{position:absolute;left:14%;width:72%;top:9%;height:76%;object-fit:contain;filter:drop-shadow(0 2cqw 2cqw rgba(0,0,0,.45))}
.wash{position:absolute;inset:0;background-size:100% 100%;opacity:.78}
.mk{position:absolute;top:10%;right:8%;width:13cqw;height:13cqw;border-radius:50%;background:#f0e6cf;color:#2a1e12;font:800 9cqw/13cqw Cairo;text-align:center;box-shadow:0 .8cqw 0 rgba(0,0,0,.3)}
.co{position:absolute;bottom:10%;left:9%;font:800 8.5cqw/1 Cairo;color:#4a3a22;opacity:.85}
.st{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:900 52cqw/1 Cairo;color:#f4ead2;opacity:.5;text-shadow:0 1cqw 2cqw rgba(0,0,0,.5)}
'''

OB2=["watch","key","raven","hourglass","compass","magnifier","lantern","pen"]
SYM={"red":"●","blue":"■","black":"✕","neutral":"○"}
COL="أبجده";
def card(L,i,state):
    o=OB2[i%8];co=f"{COL[i%5]}{i//5+1}"
    img=f'<img class="o" src="objs/{o}.png">'
    if state is None:
        extra=f'<div class="co">{co}</div>' if L=="N2" else ""
        return f'<div class="c" style="background-image:url(faces/cream2.png)">{img}{extra}</div>'
    face={"red":"red","blue":"blue","black":"black","neutral":"cream"}[state]
    if L=="N1":return f'<div class="c" style="background-image:url(faces/{face}.png)">{img}</div>'
    if L=="N2":return f'<div class="c" style="background-image:url(faces/{face}.png)">{img}<div class="mk">{SYM[state]}</div></div>'
    return f'<div class="c" style="background-image:url(faces/cream2.png)">{img}<div class="wash" style="background-image:url(faces/{face}.png)"></div><div class="st">{SYM[state]}</div></div>'
st=[None]*25
for i,c in {1:"red",4:"blue",7:"neutral",9:"red",12:"black",13:"blue",16:"red",18:"neutral",21:"blue",23:"red"}.items(): st[i]=c
LAB=[("N1","1 غرض بس","كارت غير مكشوف: ورق + غرض. المكشوف: لون الكارت كله"),("N2","2 غرض + علامة","المكشوف لون + شكل صغير بالركن (دائرة، مربع، X، فاضي). غير المكشوف إحداثي صغير أ1"),("N3","3 غطا فوق الغرض","المكشوف: لون شفاف فوق الغرض + علامة كبيرة")]
h=f'<html><head><style>{CSS}</style></head><body>'
for L,t,d in LAB:
    h+=f'<div class="sec"><div class="lab">{t}<small>{d}</small></div><div class="phone"><div class="board">'+"".join(card(L,i,st[i]) for i in range(25))+'</div></div><div><div class="zoom">'
    h+="".join(card(L,i,s) for s,i in [(None,3),("red",0),("blue",1),("black",2),("neutral",6)])+'</div></div></div>'
h+='</body></html>'
open("layouts2.html","w").write(h)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":1500,"height":900},device_scale_factor=2)
    pg.goto("file:///downloads/ninocod-v3/cardfx/layouts2.html");pg.wait_for_timeout(1000)
    pg.screenshot(path="layouts2.png",full_page=True);b.close()
