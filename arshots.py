from playwright.sync_api import sync_playwright
import shots_round as sr
def run(tag,w,h):
    with sync_playwright() as p:
        b=p.chromium.launch(); ctx=b.new_context(viewport={"width":w,"height":h})
        srv=sr.start_server()
        try:
            pages,code=sr.build_game(ctx,[])
            for pg in pages.values():
                pg.evaluate("localStorage.setItem('ninocod-lang','ar')")
            pg=pages["rs"]
            pg.click("#lang-btn") if pg.query_selector("#lang-btn") else None
            pg.wait_for_timeout(400)
            pg.screenshot(path=f"shots/{tag}-ar-lobby.png")
            pg.click("#start-btn")
            for q in pages.values(): sr.wait_state(q,"window.ninocod.state.phase==='game'")
            first=pg.evaluate("window.ninocod.state.activeTeam")
            spy=pages["rs" if first=="red" else "bs"]
            spy.wait_for_timeout(600)
            spy.screenshot(path=f"shots/{tag}-ar-board.png")
            print(tag, spy.evaluate("document.documentElement.lang+' '+document.documentElement.dir"))
        finally:
            srv.terminate(); b.close()
run("r4d",1280,900); run("r4m",390,844)
