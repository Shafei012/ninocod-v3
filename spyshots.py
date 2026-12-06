# spymaster key-view shots: tinted board + revealed neutral card, desktop+mobile
from playwright.sync_api import sync_playwright
import shots_round as sr
def run(tag, w, h):
    with sync_playwright() as p:
        b = p.chromium.launch(); ctx = b.new_context(viewport={"width":w,"height":h})
        server = sr.start_server()
        try:
            errs = []
            pages, code = sr.build_game(ctx, errs)
            pages["rs"].click("#start-btn")
            for p in pages.values(): sr.wait_state(p, "window.ninocod.state.phase==='game'")
            first = pages["rs"].evaluate("window.ninocod.state.activeTeam")
            spy = pages["rs" if first=="red" else "bs"]
            ops = pages["ro" if first=="red" else "bo"]
            spy.fill("#clue-word","test"); spy.select_option("#clue-count","1"); spy.click("#clue-btn")
            sr.wait_state(ops, "window.ninocod.state.activeRole==='ops'")
            spy.screenshot(path=f"shots/{tag}-spykey.png")
            idx = ops.evaluate("()=>window.ninocod.state.colors.findIndex((c,i)=>c==='neutral'&&!window.ninocod.state.revealed[i])")
            ops.click(f".card[data-index='{idx}']")
            sr.wait_state(spy, f"window.ninocod.state.revealed[{idx}]===true")
            spy.screenshot(path=f"shots/{tag}-spyrev.png")
        finally:
            server.terminate()
            b.close()
run("spyd", 1280, 900)
run("spym", 390, 844)
print("done")
