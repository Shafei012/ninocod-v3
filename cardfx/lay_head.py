from playwright.sync_api import sync_playwright
import random
WORDS=["مرساة","تفاحة","سهم","موز","سلة","شاطئ","بوصلة","قلعة","شمعة","قهوة","مدفع","سحابة","كهف","تاج","جبل","مفتاح","فانوس","نسر","مرآة","ساعة","سيف","نهر","قمر","حصان","مطر"]
OB=["watch","key","raven","hourglass","compass","magnifier","lantern","pen"]
# board state: 25 cards; revealed colour or None
st=[None]*25
for i,c in {1:"red",4:"blue",7:"neutral",9:"red",12:"black",13:"blue",16:"red",18:"neutral",21:"blue",23:"red"}.items(): st[i]=c
FACE={"red":"red","blue":"blue","black":"black","neutral":"cream"}
CSS='''
.uw{position:absolute;left:0;right:0;top:34%;text-align:center;font-weight:800;font-size:21cqw;line-height:1.1;color:#2a1e12}
.uw:after{content:"";display:block;margin:1.5cqw auto 0;width:42%;height:.7cqw;background:#6b5a3a;opacity:.55;border-radius:1cqw}
.rw{position:absolute;left:8%;right:8%;bottom:6%;text-align:center;font-weight:800;color:#f4ead2;text-shadow:0 .8cqw 1.4cqw rgba(0,0,0,.7);white-space:nowrap}
.rwn{color:#2a1e12;text-shadow:none}
.flip{display:flex;gap:10px;align-items:center}
.flip .c{width:150px}
*{box-sizing:border-box}body{margin:0;background:#1a1a1d;color:#ddd;font:600 20px Cairo,sans-serif;padding:20px;direction:ltr}
@font-face{font-family:Cairo;src:url(file:///downloads/ninocod-v3/ui-v2/fonts/cairo-arabic.woff2);font-weight:200 1000}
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


