import sys
from playwright.sync_api import sync_playwright
from PIL import Image
import shots_round as sr
def run(label, refs):
    with sync_playwright() as p:
        b=p.chromium.launch(); ctx=b.new_context(viewport={"width":1280,"height":1000},device_scale_factor=4)
        srv=sr.start_server()
        try:
            pages,code=sr.build_game(ctx,[])
            pages["rs"].click("#start-btn")
            for q in pages.values(): sr.wait_state(q,"window.ninocod.state.phase==='game'")
            q=pages["ro"]; q.add_style_tag(content=".winner-overlay{display:none!important} .card{rotate:0deg!important}")
            idx=q.evaluate("""(R)=>{const s=window.ninocod.state; s.style=0; document.body.dataset.style=0;
              s.icons=s.colors.map(()=>null); const out={};
              for(const [c,ref] of R){const i=s.colors.indexOf(c); out[c]=i; s.icons[i]=ref; s.revealed[i]=true;}
              window.ninocod.render(); return out;}""",refs)
            q.wait_for_timeout(1800)
            ims=[]
            for c in ("red","blue","neutral"):
                f=f"/tmp/t_{label}_{c}.png"; q.locator(f".card[data-index='{idx[c]}']").screenshot(path=f); ims.append(Image.open(f))
            w=sum(i.width for i in ims)+80; h=max(i.height for i in ims)+40
            S=Image.new('RGB',(w,h),(18,24,40)); x=20
            for i in ims: S.paste(i,(x,20)); x+=i.width+20
            S.save(f"shots/three-{label}.png")
        finally:
            srv.terminate(); b.close()
run("key",[["red",[0,0]],["blue",[0,7]],["neutral",[0,1]]])
run("alt",[["red",[0,9]],["blue",[0,0]],["neutral",[0,7]]])
print("done")
