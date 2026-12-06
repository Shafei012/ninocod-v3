from playwright.sync_api import sync_playwright
import random
WORDS=["مرساة","تفاحة","سهم","موز","سلة","شاطئ","بوصلة","قلعة","شمعة","قهوة","مدفع","سحابة","كهف","تاج","جبل","مفتاح","فانوس","نسر","مرآة","ساعة","سيف","نهر","قمر","حصان","مطر"]
OB=["watch","key","raven","hourglass","compass","magnifier","lantern","pen"]
# board state: 25 cards; revealed colour or None
st=[None]*25
for i,c in {1:"red",4:"blue",7:"neutral",9:"red",12:"black",13:"blue",16:"red",18:"neutral",21:"blue",23:"red"}.items(): st[i]=c
FACE={"red":"red","blue":"blue","black":"black","neutral":"cream"}
CSS='''
@font-face{font-family:Cairo;src:url(file:///downloads/ninocod-v3/fonts/cairo-arabic.woff2);font-weight:200 1000}
*{box-sizing:border-box}body{margin:0;background:#1a1a1d;color:#ddd;font:600 20px Cairo,sans-serif;padding:20px;direction:ltr}
.sec{display:flex;gap:26px;align-items:flex-start;margin-bottom:34px}.lab{width:150px;font-size:22px}.lab small{display:block;font-weight:400;font-size:13px;color:#9a9a9f;margin-top:6px;direction:ltr}
.phone{width:360px;background:#23232a;border-radius:18px;padding:12px;direction:rtl}
.board{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
.zoom{display:flex;gap:10px;direction:rtl}.zoom .c{width:190px}
.c{position:relative;aspect-ratio:372/230;container-type:inline-size;background-size:100% 100%;font-family:Cairo;direction:rtl;overflow:visible}
.c .o{position:absolute;object-fit:contain;filter:drop-shadow(0 2cqw 2cqw rgba(0,0,0,.45))}
.w{position:absolute;white-space:nowrap;font-weight:800;font-size:18cqw;line-height:1.1;color:#2a1e12}
/* L1 stack */
.L1.rev .o{left:22%;width:56%;top:11%;height:50%}
.L1.rev .w{left:9%;right:9%;bottom:9%;height:25%;background:#f0e6cf;border-radius:3cqw 5cqw 3cqw 4cqw;text-align:center;display:flex;align-items:center;justify-content:center;font-size:16cqw;box-shadow:0 1cqw 0 rgba(0,0,0,.25)}
.L1.un .w{left:0;right:0;top:36%;text-align:center;font-size:19cqw}
.L1.un .w:after{content:"";display:block;margin:1cqw auto 0;width:44%;height:.6cqw;background:#6b5a3a;opacity:.55;border-radius:1cqw}
/* L2 tag */
.L2.rev .o{left:10%;width:80%;top:8%;height:80%}
.L2.rev .w{right:7%;bottom:7%;background:#f0e6cf;padding:1cqw 4cqw;border-radius:4cqw;font-size:15cqw;box-shadow:0 1cqw 0 rgba(0,0,0,.3)}
.L2.un .w{right:9%;bottom:12%;font-size:19cqw}
.L2.un:before{content:"";position:absolute;left:10%;top:13%;width:12cqw;height:8cqw;border-left:.9cqw solid #6b5a3a;border-top:.9cqw solid #6b5a3a;border-radius:3cqw 0 0 0;opacity:.6}
/* L3 side (RTL: word right, object left) */
.L3.rev .o{left:6%;width:44%;top:12%;height:76%}
.L3.rev .w{right:8%;width:46%;top:0;bottom:0;display:flex;align-items:center;justify-content:center;color:#f4ead2;text-shadow:0 .8cqw 1.5cqw rgba(0,0,0,.6);font-size:17cqw;white-space:normal;text-align:center}
.L3.rev.neutral .w{color:#2a1e12;text-shadow:none}
.L3.un .w{right:10%;top:0;bottom:0;display:flex;align-items:center;font-size:19cqw}
.L3.un:before{content:"";position:absolute;left:10%;top:24%;bottom:24%;width:.8cqw;background:#6b5a3a;opacity:.5;border-radius:1cqw}
'''
def card(L,i,state,big=False,words=None):
    w=(words or WORDS)[i]
    if state is None:
        return f'<div class="c {L} un" style="background-image:url(faces/cream2.png)"><div class="w">{w}</div></div>'
    face=FACE[state];o=OB[i%len(OB)]
    ext=" neutral" if state=="neutral" else ""
    objimg='' if state=="black" and False else f'<img class="o" src="objs/{o}.png">'
    return f'<div class="c {L} rev{ext}" style="background-image:url(faces/{face}.png)">{objimg}<div class="w">{w}</div></div>'
LAB=[("L1","1 شريط تحت","الغرض فوق، الكلمة في شريط ورق تحت"),("L2","2 بطاقة ركن","الغرض كبير، الكلمة في بطاقة صغيرة بالركن"),("L3","3 جنب بجنب","الغرض يسار، الكلمة يمين (RTL)")]
h=f'<html><head><style>{CSS}</style></head><body>'
for L,t,d in LAB:
    h+=f'<div class="sec"><div class="lab">{t}<small>{d}</small></div><div class="phone"><div class="board">'+"".join(card(L,i,st[i]) for i in range(25))+'</div></div><div><div class="zoom">'
    zs=[(None,3),("red",0),("blue",1),("black",2),("neutral",6)]
    h+="".join(card(L,i,s) for s,i in zs)+'</div><div class="zoom" style="margin-top:12px">'
    h+="".join(card(L,i,s) for s,i in [(None,12),("red",4),("blue",5),("black",10),("neutral",13)])+'</div></div></div>'
h+='</body></html>'
open("layouts.html","w").write(h)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":1500,"height":900},device_scale_factor=2)
    pg.goto("file:///downloads/ninocod-v3/cardfx/layouts.html");pg.wait_for_timeout(1000)
    pg.screenshot(path="layouts.png",full_page=True);b.close()
