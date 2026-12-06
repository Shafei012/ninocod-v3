import re,urllib.parse as _u
ns={};exec(open('layoutsJ.py').read().split('css=re.sub')[0],ns);strip=ns['strip'];V=ns['V']
sx,sy,sw,sh_=30,146,312,58
S=strip(sw,sh_,**V[3][5])
m=re.sub(r'<filter.*?</filter>','',S,flags=re.S);m=re.sub(r'filter="[^"]*"','',m)
m=m.replace('style="width:100%;height:100%;display:block;overflow:visible"',f'width="{sw}" height="{sh_}"')
mk=f"-webkit-mask-image:url('data:image/svg+xml;utf8,{_u.quote(m)}');-webkit-mask-size:100% 100%"
pc=lambda a,b,c,d:f'left:{a/372*100:.2f}%;top:{b/230*100:.2f}%;width:{c/372*100:.2f}%;height:{d/230*100:.2f}%'
FILT='<svg width="0" height="0" style="position:absolute"><defs><filter id="dis" x="-5%" y="-20%" width="110%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -4 3.1" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter><filter id="wob"><feTurbulence type="turbulence" baseFrequency=".03" numOctaves="2" seed="2" result="t"/><feDisplacementMap in="SourceGraphic" in2="t" scale="2.2"/></filter></defs></svg>'
def word_css(sty,word,u):
    L=len(word);big=L<6
    if sty==1:return f'font:800 {u*(27 if big else 22):.1f}px Noto Sans Arabic,sans-serif;color:#2b2418;'
    if sty==2:return f'font:700 {u*(28 if big else 22):.1f}px Noto Naskh Arabic,serif;color:#8f7a50;text-shadow:0 {u*-.8:.2f}px 0 rgba(60,40,15,.65),0 {u*.9:.2f}px 0 rgba(255,250,235,.8);'
    if sty==3:return f'font:900 {u*(27 if big else 20):.1f}px Noto Kufi Arabic,sans-serif;color:#8c3a2a;transform:rotate(-2.5deg);filter:url(#dis);opacity:.92;mix-blend-mode:multiply;'
    if sty==4:return f'font:600 {u*(22 if big else 17):.1f}px Noto Nastaliq Urdu,serif;color:#3a2d1e;filter:url(#wob);line-height:1.1;'
    if sty==5:return f'font:800 {u*(27 if big else 21):.1f}px Noto Kufi Arabic,sans-serif;color:#efe3c6;text-shadow:0 {u*.7:.2f}px 0 rgba(0,0,0,.5);'
def card(wpx,sty,word):
    u=wpx/372
    dark=f'<div style="position:absolute;inset:0;background:#3b2f22;opacity:.86;{mk}"></div>' if sty==5 else ''
    return (f'<div style="position:relative;width:{wpx}px;aspect-ratio:372/230;background:url(facePaper.png) 0 0/100% 100%">'
      f'<div style="position:absolute;{pc(sx,sy,sw,sh_)}">{S}<div style="position:absolute;inset:0;background:url(stripMap.png) 0 0/100% 100%;mix-blend-mode:soft-light;{mk}"></div>{dark}'
      f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;direction:rtl;{word_css(sty,word,u)}">{word}</div></div></div>')
T={1:"1 حبر واضح (خط سميك حديث)",2:"2 مطبعة محفورة في الورق (letterpress)",3:"3 ختم مطاطي بحبر باهت",4:"4 خط يد / تعليق",5:"5 شريط غامق وكلمة فاتحة (تيب)"}
h_='<html><head><style>body{margin:0;background:#1a1a1d;color:#cfcfd4;font:600 14px "Noto Sans Arabic";padding:20px}.r{display:flex;gap:18px;margin-bottom:12px;align-items:flex-end}.t{direction:rtl;margin-bottom:4px}.s small{font-size:10px;color:#999;display:block}</style></head><body>'+FILT
for st in range(1,6):
    h_+=f'<div class="t" style="direction:rtl">{T[st]}</div><div class="r">'
    for wd in ("قلم","ميكروفون"):
        h_+=f'<div>{card(330,st,wd)}</div><div class="s">{card(61,st,wd)}<small>61×38</small></div>'
    h_+='</div>'
open("wordStyles.html","w").write(h_+'</body></html>')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pge=b.new_page(viewport={"width":900,"height":800},device_scale_factor=1.5)
    pge.goto("file:///downloads/ninocod-v3/cardfx/wordStyles.html");pge.wait_for_timeout(1500)
    pge.screenshot(path="wordStyles.png",full_page=True);b.close()
