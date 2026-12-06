import re
s=open("layoutsStrip.py").read()
exec(s.split("def card(col,i)")[0])
SV=SV.replace('#e9dcb8','#dcc999')
WORDS=["مرساة","تفاحة","سهم","موز","سلة","شاطئ","بوصلة","قلعة","شمعة","قهوة","مدفع","سحابة","كهف","تاج","جبل","مفتاح","فانوس","نسر","ميكروفون","ساعة","سيف","السلحفاة","قمر","حصان","مطر"]
CSS2=CSS+'''
.st2{position:absolute;left:8%;right:8%;bottom:9%;height:36%}.st2 svg{width:100%;height:100%;display:block}
.w{position:absolute;left:10%;right:10%;text-align:center;font-weight:800;color:#2a1e12;white-space:nowrap;line-height:1}
.w1{bottom:9%;height:36%;display:flex;align-items:center;justify-content:center}
.w2{top:0;bottom:0;display:flex;align-items:center;justify-content:center}
.g2{display:grid;grid-template-columns:repeat(3,200px);gap:12px;direction:ltr}
'''
def c1(w):
    fs=min(19,115/len(w)*1.0);return f'<div class="c" style="background-image:url(faces/cream2.png)"><div class="st2">{SV}</div><div class="w w1" style="font-size:{fs:.1f}cqw">{w}</div></div>'
def c2(w):
    fs=min(23,150/len(w));return f'<div class="c" style="background-image:url(faces/cream2.png)"><div class="w w2" style="font-size:{fs:.1f}cqw">{w}</div></div>'
def board(f):return '<div class="phone"><div class="board">'+''.join(f(w) for w in WORDS)+'</div></div>'
h=f'<html><head><style>{CSS2}</style></head><body><div class="row"><div><div style="margin-bottom:8px;font-size:18px">1) الكلمة في شريط تحت</div>{board(c1)}</div><div><div style="margin-bottom:8px;font-size:18px">2) الكلمة في النص</div>{board(c2)}</div></div>'
h+='<div style="font-size:17px;margin-bottom:8px">تكبير (قصيرة، متوسطة، ميكروفون، السلحفاة): 1 فوق، 2 تحت</div><div class="g2">'
for f in (c1,c2):
    for w in ["سهم","بوصلة","ميكروفون"]:h+=f(w)
h+='</div><div class="g2" style="margin-top:12px">'+c1("السلحفاة")+c2("السلحفاة")+'</div></body></html>'
open("layoutsG.html","w").write(h)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={"width":1000,"height":900},device_scale_factor=2)
    pg.goto("file:///downloads/ninocod-v3/cardfx/layoutsG.html");pg.wait_for_timeout(1000)
    pg.screenshot(path="layoutsG.png",full_page=True);b.close()
