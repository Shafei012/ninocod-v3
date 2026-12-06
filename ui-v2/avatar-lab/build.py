import json, os
HERE=os.path.dirname(os.path.abspath(__file__))
seals=json.load(open(os.path.join(HERE,"seals.json")))
SYM=["compass","key","book","hourglass","raven","locket"]
LET=["ر","ع","س","ب","م","ن"]
WAX=[("#a5252f","#5f1219","#c94450"),("#31557b","#1c3350","#4a7aa6"),("#8a6a2a","#4f3a12","#c9a35a"),
     ("#4a5a3a","#28331e","#77895f"),("#2b2e36","#0a0b0f","#5a6070"),("#7a3a2a","#432015","#b06044")]
ROT=[-3,2,-1.5,3,-2,1.5]

def wax(i,s):
    c,clo,chi=WAX[i%6]; p=seals[i]["path"]
    return f'''<span class="seal" style="--waxc:{c};--waxlo:{clo};--waxhi:{chi};width:{s}px;height:{s}px;font-size:{s}px;rotate:{ROT[i]}deg">
<svg viewBox="0 0 100 100" aria-hidden="true">
<defs><radialGradient id="g{i}_{s}" cx="36%" cy="26%" r="80%"><stop offset="0" stop-color="var(--waxhi)"/><stop offset="52%" stop-color="var(--waxc)"/><stop offset="100%" stop-color="var(--waxlo)"/></radialGradient></defs>
<path d="{p}" fill="url(#g{i}_{s})" stroke="var(--waxlo)" stroke-width="1.4"/>
<path d="{p}" fill="none" stroke="rgba(255,255,255,.22)" stroke-width=".8" transform="translate(-.6,-.8) scale(.985) translate(.3,.4)"/>
<circle cx="50" cy="50" r="35" fill="none" stroke="rgba(0,0,0,.3)" stroke-width="2.4"/>
<circle cx="50" cy="50" r="32" fill="none" stroke="rgba(255,255,255,.14)" stroke-width=".9"/>
</svg><span class="sealletter">{LET[i]}</span></span>'''

def medal(i,s):
    return f'<span class="medal" style="width:{s}px;height:{s}px"><img src="../themes/engraver/symbols/{SYM[i]}.webp" alt=""></span>'

def port(i,s):
    f=f"portraits/p{i}.png"
    if not os.path.exists(os.path.join(HERE,f)): return f'<span class="medal ph" style="width:{s}px;height:{s}px">?</span>'
    return f'<span class="port" style="width:{s}px;height:{s}px"><img src="{f}" alt=""></span>'

def row(kind,s):
    fn={"seal":wax,"medal":medal,"port":port}[kind]
    return "".join(fn(i,s) for i in range(6))

def card(kind,title,desc,note):
    return f'''<section class="card">
<div class="chead"><b>{title}</b><span>{desc}</span></div>
<div class="rwrap"><span class="rlbl">المقعد · 96</span><div class="r big">{row(kind,96)}</div></div>
<div class="rwrap"><span class="rlbl">صف اللاعب · 44</span><div class="r mid">{row(kind,44)}</div></div>
<div class="rwrap"><span class="rlbl">سجل اللعب · 22</span><div class="r sml">{row(kind,22)}</div></div>
<p class="note">{note}</p></section>'''

html=f'''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>avatar directions</title>
<style>
html,body{{background:radial-gradient(1200px 700px at 50% -10%,#1b2748,#0c1020 55%,#070a15)}}
body{{margin:0;padding:24px 20px 36px;font-family:'Noto Naskh Arabic','Cormorant Garamond',serif;color:#efe3c8;width:1080px}}
h1{{font:700 27px 'Cormorant Garamond','Noto Naskh Arabic',serif;color:#e8c97c;margin:0 0 3px}}
.sub{{color:#9a927c;font-size:14px;margin:0 0 18px}}
.card{{position:relative;margin:0 0 16px;padding:16px 20px 14px;border-radius:14px;isolation:isolate;color:#2b2218;
 background:linear-gradient(180deg,#f2e7cd,#e2d2ae);box-shadow:0 14px 26px rgba(0,0,0,.5),inset 0 0 0 1px rgba(138,112,72,.5)}}
.chead{{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin:0 0 10px}}
.chead b{{font-size:20px;color:#2b2218}}
.chead span{{font-size:13.5px;color:#6b5a3e}}
.rwrap{{display:flex;align-items:center;gap:14px;padding:7px 0;border-top:1px solid rgba(138,112,72,.35)}}
.rwrap:first-of-type{{border-top:0}}
.rlbl{{flex:0 0 108px;font-size:12.5px;font-weight:700;letter-spacing:.06em;color:#8a7048;text-align:left;direction:ltr}}
.r{{display:flex;align-items:center;gap:14px;flex:1;justify-content:flex-start}}
.r.mid{{gap:12px}}.r.sml{{gap:10px}}
.seal{{position:relative;display:inline-grid;place-items:center;flex:0 0 auto;filter:drop-shadow(0 3px 3px rgba(0,0,0,.4))}}
.seal svg{{position:absolute;inset:0;width:100%;height:100%}}
.sealletter{{position:relative;font-family:'Noto Naskh Arabic',serif;font-weight:700;font-size:.46em;line-height:1;color:rgba(255,242,224,.94);
 text-shadow:0 -1px 0 rgba(0,0,0,.6),0 1px 0 rgba(255,255,255,.22);transform:translateY(-.04em)}}
.medal{{position:relative;display:inline-grid;place-items:center;flex:0 0 auto;border-radius:50%;
 background:radial-gradient(circle at 34% 26%,#f9f1de,#e6d7b6 60%,#cdb98f);border:2px solid #8a6a2a;
 box-shadow:inset 0 0 0 2px rgba(255,255,255,.55),inset 0 -3px 7px rgba(120,90,40,.4),0 3px 5px rgba(0,0,0,.4)}}
.medal img{{width:64%;height:64%;object-fit:contain;filter:sepia(.5) saturate(1.15) contrast(1.2) drop-shadow(0 1px 1px rgba(60,40,20,.5))}}
.medal.ph{{font:700 11px serif;color:#8a7048}}
.port{{position:relative;display:inline-grid;place-items:center;flex:0 0 auto;border-radius:50%;overflow:hidden;
 background:#efe3c8;border:2px solid #8a6a2a;box-shadow:0 3px 5px rgba(0,0,0,.4)}}
.port img{{width:100%;height:100%;object-fit:cover;mix-blend-mode:multiply}}
.note{{margin:8px 0 0;font-size:13px;color:#6b5a3e}}
</style></head><body>
<h1>اتجاهات الأفاتار — نينوكود</h1>
<p class="sub">ثلاثة اتجاهات، كل اتجاه بثلاثة مقاسات كما ستظهر فعلاً: المقعد 96px، صف اللاعب 44px، سطر السجل 22px.</p>
{card("seal","أ) أختام شمعية بحروف","لكل لاعب ختم شمعي مضغوط بلونه وشكله، والحرف الأول من اسمه محفور داخله","الأوضح على مقاس 22px، ويبقى مقروءاً على 44. الأقرب إلى هوية الغلاف: ختم وحبر ونحاس.")}
{card("port","ب) بورتريهات بنقش الحبر","وجوه بحفر نحاسي على قرص ورقي، على طريقة بورتريهات الكتب القديمة","الأجمل على 96px، لكنه على 22px يصبح بقعة حبر، لذا يجب أن يبقى الاسم واضحاً بجانبه.")}
{card("medal","ج) رموز منقوشة على ميدالية نحاسية","رموز من عالم الكروت نفسه: بوصلة، مفتاح، كتاب، ساعة رملية، غراب، ميدالية","بلا توليد أصلاً وأسرع تنفيذ، لكن الرمز غير شخصي وقد يلتبس برموز الكروت.")}
</body></html>'''
open(os.path.join(HERE,"avatars.html"),"w",encoding="utf-8").write(html)
print("built")
