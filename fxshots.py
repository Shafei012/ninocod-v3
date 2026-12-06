import time
from playwright.sync_api import sync_playwright
import shots_round as sr
def run(tag, w, h):
    with sync_playwright() as p:
        b = p.chromium.launch(); ctx = b.new_context(viewport={"width":w,"height":h})
        srv = sr.start_server()
        try:
            pages, code = sr.build_game(ctx, [])
            pages["rs"].click("#start-btn")
            for pg in pages.values(): sr.wait_state(pg, "window.ninocod.state.phase==='game'")
            first = pages["rs"].evaluate("window.ninocod.state.activeTeam")
            spy = pages["rs" if first=="red" else "bs"]
            ops = pages["ro" if first=="red" else "bo"]
            spy.fill("#clue-word","test"); spy.select_option("#clue-count","1"); spy.click("#clue-btn")
            sr.wait_state(ops, "window.ninocod.state.activeRole==='ops'")
            idx = ops.evaluate("()=>window.ninocod.state.colors.findIndex((c,i)=>c==='assassin'&&!window.ninocod.state.revealed[i])")
            ops.click(f".card[data-index='{idx}']")
            ops.wait_for_selector(".winner-overlay.show", timeout=6000)
            time.sleep(0.25)
            ops.screenshot(path=f"shots/{tag}-fx-assassin.png")
            time.sleep(1.2)
            ops.screenshot(path=f"shots/{tag}-fx-winner.png")
        finally:
            srv.terminate(); b.close()
run("fxd", 1280, 900); run("fxm", 390, 844)
print("fx done")
