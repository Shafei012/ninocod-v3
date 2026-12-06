import sys
from playwright.sync_api import sync_playwright
import shots_round as sr
tag = sys.argv[1]
STY = int(sys.argv[2]) if len(sys.argv)>2 else None
def ev(pg, js): return pg.evaluate(js)
def run(name, w, h, mobile=False):
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width":w,"height":h}, is_mobile=mobile, has_touch=mobile)
        srv = sr.start_server()
        try:
            pages, code = sr.build_game(ctx, [])
            pages["rs"].click("#start-btn")
            for q in pages.values(): sr.wait_state(q, "window.ninocod.state.phase==='game'")
            if STY is not None:
                for q in pages.values(): q.evaluate(f"window.ninocod.state.style={STY}; document.body.dataset.style={STY}")
            for q in pages.values(): q.add_style_tag(content=".winner-overlay{display:none!important}")
            S = "window.ninocod.state"
            def team_pages():
                t = ev(pages["rs"], S+".activeTeam")
                return (pages["rs"],pages["ro"]) if t=="red" else (pages["bs"],pages["bo"]), t
            def clue(n):
                (spy,ops),t = team_pages()
                spy.fill("#clue-word","test"); spy.select_option("#clue-count",str(min(n,9))) ; spy.click("#clue-btn")
                sr.wait_state(ops, S+".activeRole==='ops'")
            def click_color(color, count):
                (spy,ops),t = team_pages()
                for _ in range(count):
                    i = ev(ops, f"()=>{S}.colors.findIndex((c,i)=>c==='{color}'&&!{S}.revealed[i])")
                    ops.click(f".card[data-index='{i}']"); ops.wait_for_timeout(700)
            t0 = ev(pages["rs"], S+".activeTeam"); other = "blue" if t0=="red" else "red"
            clue(5); click_color(t0, 4); click_color(other, 1)
            clue(4); click_color(other, 3); click_color("neutral", 1)
            clue(3); click_color(t0, 1); click_color("neutral", 1)
            clue(2); click_color(other, 1); click_color("assassin", 1) if False else None
            pages["bo"].wait_for_timeout(900)
            # final: spy view (key) and ops view, assassin revealed last
            (spy,ops),t = team_pages()
            click_color("neutral", 1)
            clue(1); click_color("assassin", 1)
            ops.wait_for_timeout(1200)
            for k in ("ro","bo"):
                pages[k].screenshot(path=f"shots/{tag}-{name}-rev-{k}.png")
            pages["ro"].screenshot(path=f"shots/{tag}-{name}-rev.png")
        finally:
            srv.terminate(); b.close()
run(f"d{STY}",1280,900); run(f"m{STY}",390,844,True)
print("rev done")
