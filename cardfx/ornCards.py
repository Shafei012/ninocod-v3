src=open("layoutsJ.py").read().split("css=re.sub")[0]
exec(src)
n_,sx,sy,sw,sh_,k=V[3]
STRIP=strip(sw,sh_,**k)
import re as _re,urllib.parse as _u
_m=_re.sub(r'<filter.*?</filter>','',STRIP,flags=_re.S)
_m=_re.sub(r'filter="[^"]*"','',_m)
_m=_m.replace('style="width:100%;height:100%;display:block;overflow:visible"','width="312" height="58"')
MASK=_u.quote(_m)
def im(file,x,y,w,op=1,tf='',h=None):
    hh=f'height:{h/H*100:.2f}%;' if h else ''
    return f'<img src="{file}" style="position:absolute;left:{x/W*100:.2f}%;top:{y/H*100:.2f}%;width:{w/W*100:.2f}%;{hh}mix-blend-mode:multiply;opacity:{op};transform:{tf}">'
def corners(x0,y0,x1,y1,w,op):
    ch=w*650/748
    return (im("orn_corner_c.png",x0,y0,w,op)+im("orn_corner_c.png",x1-w,y0,w,op,'scaleX(-1)')+im("orn_corner_c.png",x0,y1-ch,w,op,'scaleY(-1)')+im("orn_corner_c.png",x1-w,y1-ch,w,op,'scale(-1,-1)'))
def band(x,y,w,op,rot=0):
    bh=w*136/1506
    if rot==0: return im("orn_band_c.png",x,y,w,op)
    # vertical band: rotate about its centre
    cx,cy=x+w/2,y+bh/2
    return f'<img src="orn_band_c.png" style="position:absolute;left:{x/W*100:.2f}%;top:{y/H*100:.2f}%;width:{w/W*100:.2f}%;mix-blend-mode:multiply;opacity:{op};transform:rotate({rot}deg)">'
def clipwrap(inner):
    return f'<div style="position:absolute;left:{17/W*100:.2f}%;top:{17/H*100:.2f}%;width:{338/W*100:.2f}%;height:{196/H*100:.2f}%;overflow:hidden">'+inner.replace('PLACE','')+'</div>'
def card(wpx,v):
    ink=''
    if v==1:
        # corners heavy + top band + side bands
        cw=120
        inner=corners(17,17,355,213,cw,.9)
        tb=band(17+cw*.55,17+3,338-cw*1.1,.7)
        inner_top=tb
        # side bands: vertical, rotate -90 (left) and 90 (right), hand-placed
        bw=170;bh=bw*136/1506
        side=(f'<img src="orn_band_c.png" style="position:absolute;left:{(24-bw/2+bh/2)/W*100:.2f}%;top:{(115-bh/2)/H*100:.2f}%;width:{bw/W*100:.2f}%;mix-blend-mode:multiply;opacity:.7;transform:rotate(90deg)">'
              f'<img src="orn_band_c.png" style="position:absolute;left:{(348-bw/2-bh/2)/W*100:.2f}%;top:{(115-bh/2)/H*100:.2f}%;width:{bw/W*100:.2f}%;mix-blend-mode:multiply;opacity:.7;transform:rotate(-90deg)">')
        ink=clipwrap(inner+inner_top+side)
    if v==3:
        ink=clipwrap(corners(17,17,355,213,78,.8))
    strip_html=f'<div style="position:absolute;left:{sx/W*100:.2f}%;top:{sy/H*100:.2f}%;width:{sw/W*100:.2f}%;height:{sh_/H*100:.2f}%">{STRIP}<div style="position:absolute;inset:0;background:url(stripMap.png) 0 0/100% 100%;mix-blend-mode:soft-light;-webkit-mask-image:url(\'data:image/svg+xml;utf8,{MASK}\');-webkit-mask-size:100% 100%"></div></div>'
    over=''
    if v==2:
        cw=44;ch=cw*650/748
        over=(im("orn_corner_c.png",sx-6,sy-5,cw,.95)+im("orn_corner_c.png",sx+sw-cw+6,sy-5,cw,.95,'scaleX(-1)')+im("orn_corner_c.png",sx-6,sy+sh_-ch+5,cw,.95,'scaleY(-1)')+im("orn_corner_c.png",sx+sw-cw+6,sy+sh_-ch+5,cw,.95,'scale(-1,-1)'))
    return f'<div style="position:relative;width:{wpx}px;aspect-ratio:372/230;background:url(facePaper.png) 0 0/100% 100%">{ink}{strip_html}{over}</div>'
L=[("1 زخرفة نبات على الإطار الداخلي، أتقل في الأركان (غصن في الأركان + شريط فوق وعلى الجنبين)",1),("2 زخرفة على إطار الشريط فقط، الكارت ورق خشن سادة",2),("3 ورق خشن + زخرفة خفيفة في الأركان فقط",3)]
pg_='<html><head><style>body{margin:0;background:#1a1a1d;color:#cfcfd4;font:600 15px Cairo,sans-serif;padding:26px;direction:rtl}</style></head><body><div style="display:flex;flex-direction:column;gap:22px">'
for t,v in L:
    pg_+=f'<div style="display:flex;gap:28px;align-items:flex-end;direction:ltr"><div style="direction:rtl"><div style="margin-bottom:6px">{t}</div><div style="direction:ltr">{card(600,v)}</div></div><div style="display:flex;gap:16px;align-items:flex-end;direction:ltr"><div>{card(61,v)}<div style="font-size:12px;color:#999">61×38</div></div><div>{card(122,v)}<div style="font-size:12px;color:#999">×2</div></div></div></div>'
pg_+='</div></body></html>'
open("ornCards.html","w").write(pg_)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pge=b.new_page(viewport={"width":1000,"height":900},device_scale_factor=1.5)
    pge.goto("file:///downloads/ninocod-v3/cardfx/ornCards.html");pge.wait_for_timeout(1500)
    pge.screenshot(path="ornCards.png",full_page=True);b.close()
