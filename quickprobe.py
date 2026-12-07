import subprocess, sys, time, socket
from playwright.sync_api import sync_playwright
PORT=4833; BASE="http://localhost:%d"%PORT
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
        b=pw.chromium.launch(); ctx=b.new_context(viewport={"width":1280,"height":950})
        errs=[]
        host=ctx.new_page(); host.on("pageerror",lambda e: errs.append(str(e)))
        host.goto(BASE); host.fill("#nick","Rania"); host.click("#create-btn")
        host.wait_for_function("window.ninocod&&window.ninocod.state&&window.ninocod.state.code")
        code=host.evaluate("window.ninocod.state.code")
        pg={}
        for k,nm in {"ro":"Omar","bs":"Salma","bo":"Badr"}.items():
            p=ctx.new_page(); p.goto(BASE); p.fill("#nick",nm); p.fill("#code-input",code); p.click("#join-btn")
            p.wait_for_function("window.ninocod&&window.ninocod.state"); pg[k]=p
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
        print("errors:",errs[:4])
        print("texts:",pg["bo"].evaluate("()=>[...document.querySelectorAll('#board .card .word')].map(w=>w.textContent.trim()).slice(0,6)"))
        print("rules:",pg["bo"].evaluate("()=>[...document.querySelectorAll('#board .card .wrule')].slice(0,3).map(n=>n.getAttribute('d'))"))
finally:
    srv.terminate()
