import re,sys
from playwright.sync_api import sync_playwright
j=open('game.js',encoding='utf-8').read()
a=j.index('const ART_SETS=['); b=j.index('const STYLE_COUNT')
js=j[a:b]
html='<body style="background:#16203a;margin:0;padding:10px;font:11px sans-serif;color:#fff"><script>'+js+'''
document.body.innerHTML=ART_SETS.map((A,s)=>'<div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px;align-items:center"><b style="width:20px">'+s+'</b>'+A.map((x,i)=>'<div style="width:110px;height:110px;background:#3a4a6a;border-radius:8px;position:relative"><svg viewBox="0 0 48 48" width="110" height="110" fill="none" stroke="#f4eddb" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'+x+'</svg><i style="position:absolute;left:4px;top:2px;font-size:10px">'+i+'</i></div>').join('')+'</div>').join('');
document.querySelectorAll('.d').forEach(e=>{e.style.strokeWidth=1;e.style.opacity=.7});
</script>'''
open('/tmp/sheet.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1500,"height":720}); pg.goto('file:///tmp/sheet.html'); pg.screenshot(path=sys.argv[1] if len(sys.argv)>1 else 'shots/sheet-before.png'); b.close()
