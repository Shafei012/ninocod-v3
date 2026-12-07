import subprocess, sys, time, socket
from playwright.sync_api import sync_playwright
PORT=4828; BASE="http://localhost:%d"%PORT; OUT="/downloads/muse-etch"
def wait_port(p,t=10):
    t0=time.time()
    while time.time()-t0<t:
        try: socket.create_connection(("127.0.0.1",p),.3).close(); return True
        except OSError: time.sleep(.2)
    return False
srv=subprocess.Popen([sys.executable,"-m","http.server",str(PORT),"--directory","/downloads/ninocod-v3/ui-v2"],
                     stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
assert wait_port(PORT)
try:
    with sync_playwright() as pw:
        b=pw.chromium.launch()
        ctx=b.new_context(viewport={"width":1280,"height":950}, device_scale_factor=3)
        host=ctx.new_page(); host.goto(BASE); host.fill("#nick","Rania"); host.click("#create-btn")
        host.wait_for_function("window.ninocod && window.ninocod.state && window.ninocod.state.code")
        code=host.evaluate("window.ninocod.state.code")
        pg={}
        for k,nm in {"ro":"Omar","bs":"Salma","bo":"Badr"}.items():
            p=ctx.new_page(); p.goto(BASE); p.fill("#nick",nm); p.fill("#code-input",code); p.click("#join-btn")
            p.wait_for_function("window.ninocod && window.ninocod.state"); pg[k]=p
        for p in [host]+list(pg.values()):
            p.wait_for_function("Object.keys(window.ninocod.state.players).length===4")
        host.click("#seat-red-spy"); pg["ro"].click("#seat-red-ops")
        pg["bs"].click("#seat-blue-spy"); pg["bo"].click("#seat-blue-ops")
        for p in [host]+list(pg.values()):
            p.wait_for_function("Object.values(window.ninocod.state.players).filter(x=>x.team&&x.role).length===4")
        host.click("#start-btn")
        for p in [host]+list(pg.values()):
            p.wait_for_function("window.ninocod.state.phase==='game'")
        time.sleep(1.2)
        ops=pg["ro"] if host.evaluate("window.ninocod.state.activeTeam")=="red" else pg["bo"]
        spy=None
        for p in [host]+list(pg.values()):
            try:
                if p.evaluate("getComputedStyle(document.querySelector('#clue-form')).display")!="none":
                    spy=p; break
            except Exception: pass
        spy.evaluate("(()=>{document.querySelector('#clue-word').value='ANIMAL';document.querySelector('#clue-count').value='3';document.querySelector('#clue-btn').click();})()")
        host.wait_for_function("window.ninocod.state.clue", timeout=8000)
        time.sleep(0.5)
        st=host.evaluate("window.ninocod.state")
        mine=[i for i in range(25) if st["colors"][i]==st["activeTeam"]][0]
        print("team",st["activeTeam"],"idx",mine)
        ops.screenshot(path=OUT+"/_rule-board-before.png", clip={"x":150,"y":240,"width":640,"height":300})
        card=ops.query_selector_all("#board .card")[mine]
        card.screenshot(path=OUT+"/_rule-small-before.png")
        print("small card", card.bounding_box())
        # a big one: the enlarged/peek face if it exists, else scale the crop
        ops.evaluate("document.querySelectorAll('#board .card')[%d].click()"%mine)
        time.sleep(0.3)
        ops.evaluate("document.querySelectorAll('#board .card')[%d].click()"%mine)
        host.wait_for_function("window.ninocod.state.revealed[%d]===true"%mine, timeout=8000)
        time.sleep(0.7)
        card2=ops.query_selector_all("#board .card")[mine]
        card2.screenshot(path=OUT+"/_rule-small-after.png")
        # board strip at large size
        ops.screenshot(path=OUT+"/_rule-board-after.png", clip={"x":150,"y":240,"width":640,"height":300})
        print("ok")
finally:
    srv.terminate()
