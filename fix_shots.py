import os, subprocess, sys, time, socket
from playwright.sync_api import sync_playwright
PORT=4827; BASE="http://localhost:%d"%PORT; OUT="/downloads/muse-etch/screens"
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
        ctx=b.new_context(viewport={"width":1280,"height":950})
        home=ctx.new_page(); home.goto(BASE); home.fill("#nick","Rania"); time.sleep(0.6)
        home.click("#sound-btn"); time.sleep(0.4)
        sb=home.query_selector("#sound-btn")
        box=sb.bounding_box(); print("sound box",box)
        x0=max(0,box["x"]-260)
        home.screenshot(path=OUT+"/14-sound-off.png",
                        clip={"x":x0,"y":0,"width":min(560,1280-x0),"height":int(box["y"]+box["height"]+30)})
        home.click("#sound-btn"); time.sleep(0.2)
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
        time.sleep(1.0)
        el=host.evaluate_handle("()=>document.querySelector('#score-red-num').closest('.panel,.scorebar,#scorebar,div').parentElement")
        h=el.as_element()
        print("score el box", h.bounding_box())
        h.screenshot(path=OUT+"/09-score-bar.png")
        mctx=b.new_context(viewport={"width":390,"height":844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        m=mctx.new_page(); m.goto(BASE); m.fill("#nick","Mona"); time.sleep(0.8)
        m.screenshot(path=OUT+"/12-home-mobile.png")
        m.evaluate("(c)=>{document.querySelector('#code-input').value=c;document.querySelector('#join-btn').click();}", code)
        try:
            m.wait_for_function("window.ninocod && window.ninocod.state && window.ninocod.state.code", timeout=8000)
            time.sleep(1.2); m.screenshot(path=OUT+"/13-lobby-mobile.png"); print("mobile lobby ok")
        except Exception as e:
            print("mobile join failed", e)
        print("done")
finally:
    srv.terminate()
