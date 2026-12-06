import sys
from playwright.sync_api import sync_playwright
from PIL import Image
import shots_round as sr
ROWS=[("A1 Archive SVG, line + hatch (v3 style 0)",0,[0,1],None),
("A2 Nautical SVG + hatch (style 1)",1,[1,1],None),
("A3 Space SVG + hatch (style 2)",2,[2,1],None),
("A4 Archive SVG, line only, no hatch (earlier)",0,[0,1],".tone{display:none!important}"),
("A5 Raster ink, Mohamed's own crops (style 3)",3,["r","key"],None)]
out=[]
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={"width":1280,"height":1000},device_scale_factor=2)
    srv=sr.start_server()
    try:
        pages,code=sr.build_game(ctx,[])
        pages["rs"].click("#start-btn")
        for q in pages.values(): sr.wait_state(q,"window.ninocod.state.phase==='game'")
        q=pages["ro"]; q.add_style_tag(content=".winner-overlay{display:none!important} .card{rotate:0deg!important}")
        for k,(name,st,ref,css) in enumerate(ROWS):
            h=None
            if css: h=q.add_style_tag(content=css)
            q.evaluate("""([st,ref])=>{const s=window.ninocod.state; s.style=st; document.body.dataset.style=st;
              s.icons=s.colors.map(()=>null);for(const c of ['red','blue','neutral']){const i=s.colors.indexOf(c); s.icons[i]=ref; s.revealed[i]=true;}
              document.querySelectorAll('.face-icon').forEach(e=>e.remove()); window.ninocod.render();}""",[st,ref])
            q.wait_for_timeout(1500)
            ims=[]
            for c in ("red","blue","neutral"):
                i=q.evaluate("(c)=>window.ninocod.state.colors.indexOf(c)",c)
                f=f"/tmp/r_{k}_{c}.png"; q.locator(f".card[data-index='{i}']").screenshot(path=f); ims.append(Image.open(f).convert("RGB"))
            row=Image.new("RGB",(sum(i.width for i in ims)+20,max(i.height for i in ims)),(28,28,31)); x=0
            for i in ims: row.paste(i,(x,0)); x+=i.width+10
            row.save(f"/tmp/row{k}.png"); print(name,row.size)
            if h: q.evaluate("document.querySelectorAll('style').forEach(s=>{if(s.textContent.includes('.tone{display:none'))s.remove()})")
    finally:
        srv.terminate(); b.close()
