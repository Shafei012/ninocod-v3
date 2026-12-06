src=open("wordArt.py").read().split("TT={")[0]
exec(src)
names=open("inknames.txt").read().split()
SZ={n:_I.open(f"inkc_{n}.png").size for n in names}
AR={"ginkgo":"غصن جنكة"}
H='<html><head><style>body{margin:0;background:#1a1a1d;color:#cfcfd4;font:600 13px "Noto Sans Arabic";padding:16px}.g{display:grid;grid-template-columns:repeat(4,auto);gap:18px 22px}.i{display:flex;gap:8px;align-items:flex-end}.n{font:700 18px sans-serif;color:#e8dcc0;margin-bottom:3px}small{font-size:10px;color:#999;display:block}</style></head><body>'+FILT+'<div class="g">'
for k,a in enumerate(names,1):
    H+=f'<div><div class="n">{k} {a}</div><div class="i">{cardA(250,a,"قلم")}<div>{cardA(61,a,"قلم")}<small>61×38</small></div></div></div>'
open("wordArtAll.html","w").write(H+'</div></body></html>')
with sync_playwright() as p:
    b=p.chromium.launch();pge=b.new_page(viewport={"width":1380,"height":800},device_scale_factor=1.3)
    pge.goto("file:///downloads/ninocod-v3/cardfx/wordArtAll.html");pge.wait_for_timeout(2000)
    pge.screenshot(path="wordArtAll.png",full_page=True);b.close()
