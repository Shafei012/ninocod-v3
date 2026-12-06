import sys
from playwright.sync_api import sync_playwright
import shots_round as sr
STY=int(sys.argv[1]); TAG=sys.argv[2]
def run(name,w,h,mobile=False):
    with sync_playwright() as p:
        b=p.chromium.launch(); ctx=b.new_context(viewport={"width":w,"height":h},is_mobile=mobile,has_touch=mobile)
        srv=sr.start_server()
        try:
            pages,code=sr.build_game(ctx,[])
            pages["rs"].click("#start-btn")
            for q in pages.values(): sr.wait_state(q,"window.ninocod.state.phase==='game'")
            q=pages["ro"]
            q.add_style_tag(content=".winner-overlay{display:none!important}")
            q.evaluate("""(S)=>{const s=window.ninocod.state; s.style=S; document.body.dataset.style=S;
              s.pool=window.ninocod.makePool(S); let k=0; s.icons=s.colors.map(c=>c==='assassin'?null:s.pool[k++]);
              s.revealed=s.colors.map(()=>true); window.ninocod.render();}""",STY)
            q.wait_for_timeout(1800)
            q.screenshot(path=f"shots/{TAG}-{name}.png", full_page=True)
        finally:
            srv.terminate(); b.close()
run("desktop",1280,1000); run("mobile",390,844,True)
print("done")
