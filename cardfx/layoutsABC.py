from playwright.sync_api import sync_playwright
WORDS=["مرساة","تفاحة","سهم","موز","سلة","شاطئ","بوصلة","قلعة","شمعة","قهوة","مدفع","سحابة","كهف","تاج","جبل","مفتاح","فانوس","نسر","ميكروفون","ساعة","سيف","السلحفاة","قمر","حصان","مطر"]
OB=["watch","key","raven","hourglass","compass","magnifier","lantern","pen"]
FACE={"red":"red","blue":"blue","black":"black","neutral":"cream"}
CSS='''
@font-face{font-family:Cairo;src:url(file:///downloads/ninocod-v3/fonts/cairo-arabic.woff2);font-weight:200 1000}
*{box-sizing:border-box}body{margin:0;background:#1a1a1d;color:#ddd;font:600 20px Cairo,sans-serif;padding:20px;direction:ltr}
.row{display:flex;gap:26px;align-items:flex-start;margin-bottom:28px}
.phone{width:360px;background:#23232a;border-radius:18px;padding:12px;direction:rtl}
.board{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
.grid{display:grid;grid-template-columns:70px repeat(3,200px);gap:10px;align-items:center;direction:ltr}
.grid .c{width:200px}.grid .h{text-align:center;font-size:17px}.grid .h small{display:block;font-size:12px;font-weight:400;color:#9a9a9f}
.c{position:relative;aspect-ratio:372/230;container-type:inline-size;background-size:100% 100%;font-family:Cairo;direction:rtl}

.u{position:absolute;left:4%;right:4%;top:34%;text-align:center;font-weight:800;line-height:1.15;white-space:nowrap}
.u:after{content:"";display:block;margin:1.5cqw auto 0;width:42%;height:.7cqw;opacity:.55;border-radius:1cqw;background:currentColor}
.A .u{color:#2a1e12}.A .u:after{background:#6b5a3a}
.B .u{color:#f4ead2;text-shadow:0 .8cqw 1.4cqw rgba(0,0,0,.6)}.B.neutral .u{color:#2a1e12;text-shadow:none}
.o{position:absolute;left:14%;width:72%;top:6%;height:84%;object-fit:contain;filter:drop-shadow(0 2cqw 2cqw rgba(0,0,0,.45))}
'''
def card(S,i,col):
    w=WORDS[i];fs=min(21,150/len(w));o=OB[i%8]
    if S=="A":return f'<div class="c A" style="background-image:url(faces/cream2.png)"><div class="u" style="font-size:{fs:.1f}cqw">{w}</div></div>'
    f=FACE[col];neu=" neutral" if col=="neutral" else ""
    if S=="B":return f'<div class="c B{neu}" style="background-image:url(faces/{f}.png)"><div class="u" style="font-size:{fs:.1f}cqw">{w}</div></div>'
    return f'<div class="c" style="background-image:url(faces/{f}.png)"><img class="o" src="objs/{o}.png"></div>'
key=["red","blue","neutral","red","blue","black","red","neutral","blue","red","blue","neutral","red","red","blue","neutral","blue","red","blue","neutral","red","blue","black"]
key=(["red","blue","neutral","red","blue","black","red","neutral","blue","red","blue","neutral","red","red","blue","neutral","blue","red","blue","neutral","red","blue","neutral","red","neutral"])
rev={2:1,6:1,11:1,17:1,21:1}  # revealed
def board(view):
    out=""
    for i in range(25):
        if i in rev: out+=card("C",i,key[i])
        elif view=="ops": out+=card("A",i,None)
        else: out+=card("B",i,key[i])
    return f'<div class="phone"><div class="board">{out}</div></div>'
h=f'<html><head><style>{CSS}</style></head><body>'
h+='<div class="row"><div><div style="margin-bottom:8px;font-size:18px">المخمّن (قبل: كلمات، بعد: رمز)</div>'+board("ops")+'</div><div><div style="margin-bottom:8px;font-size:18px">الملمّح (كلمات ملوّنة، المكشوف رمز)</div>'+board("spy")+'</div></div>'
h+='<div class="grid" style="margin-top:10px"><div></div><div class="h">أ المخمّن قبل الكشف<small>كلمة على ورق</small></div><div class="h">ب الملمّح قبل الكشف<small>كلمة على لون دوره</small></div><div class="h">ج بعد الكشف<small>رمز على اللون</small></div>'
for k,(col,i) in enumerate([("red",0),("blue",1),("black",5),("neutral",3)]):
    h+='<div style="font-size:16px;text-align:center">'+col+'</div>'
    h+=card("A",i,None)+card("B",i,col)+card("C",i,col)
h+='</div></body></html>'
open("layoutsABC.html","w").write(h)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":1000,"height":900},device_scale_factor=2)
    pg.goto("file:///downloads/ninocod-v3/cardfx/layoutsABC.html");pg.wait_for_timeout(1000)
    pg.screenshot(path="layoutsABC.png",full_page=True);b.close()
