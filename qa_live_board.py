"""Plain screenshot of the published board, no injected CSS, no cropping, no scaling tricks."""
import time
from playwright.sync_api import sync_playwright
BASE="https://shafei012.github.io/ninocod-v3/ui-v2/?net=p2p"
def st(pg): return pg.evaluate("window.ninocod && window.ninocod.state")
def wait(pg,e,t=25000): pg.wait_for_function("window.ninocod && window.ninocod.state && ("+e+")", timeout=t)
with sync_playwright() as pw:
    b=pw.chromium.launch(headless=True, )
    c1=b.new_context(viewport={"width":1440,"height":1100}, device_scale_factor=2)
    host=c1.new_page(); host.goto(BASE); time.sleep(2.0); host.screenshot(path="/downloads/rev/LIVE_landing.png"); host.fill("#nick","Rania"); host.click("#create-btn")
    wait(host,"window.ninocod.state.code"); code=host.evaluate("window.ninocod.state.code")
    others={}
    for nm in ["Omar","Salma","Badr"]:
        c=b.new_context(viewport={"width":1440,"height":1100}, device_scale_factor=2)
        pg=c.new_page(); pg.goto(BASE); pg.fill("#nick",nm); pg.fill("#code-input",code); pg.click("#join-btn"); others[nm]=(c,pg)
    wait(host,"Object.keys(window.ninocod.state.players).length===4")
    ops=others["Omar"][1]
    ops.on("console", lambda m: print("CONSOLELOG", m.type, m.text[:120]))
    host.click("#seat-red-spy"); ops.click("#seat-red-ops")
    others["Salma"][1].click("#seat-blue-spy"); others["Badr"][1].click("#seat-blue-ops")
    wait(host,"Object.values(window.ninocod.state.players).filter(x=>x.team&&x.role).length===4")
    for nm in ["Omar","Salma","Badr"]: others[nm][1].click("#ready-btn")
    time.sleep(1.2); host.click("#start-btn")
    for pg in (host,ops): wait(pg,"window.ninocod.state.phase==='game'")
    time.sleep(3.5)
    ops.screenshot(path="/downloads/rev/LIVE_board_now5.png")
    import base64
    cli=ops.context.new_cdp_session(ops)
    for name,extra in (("LIVE_board_cdp1.png",{"fromSurface":False}),("LIVE_board_cdp2.png",{"fromSurface":True,"captureBeyondViewport":True})):
        try:
            r=cli.send("Page.captureScreenshot", dict({"format":"png"}, **extra))
            open("/downloads/rev/"+name,"wb").write(base64.b64decode(r["data"]))
            print("CDP OK", name)
        except Exception as e:
            print("CDP FAIL", name, type(e).__name__, str(e)[:80])
    print("OK board", ops.evaluate("document.querySelectorAll('#board .card').length"), "cards")
    b.close()
