import subprocess, sys, time, socket
from playwright.sync_api import sync_playwright
PORT=4832; BASE="http://localhost:%d"%PORT; OUT="/downloads/muse-etch"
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
        errs=[]
        host=ctx.new_page(); host.on("pageerror", lambda e: errs.append("HOST:"+str(e)))
        host.on("console", lambda m: errs.append("HOSTC:"+m.text) if m.type=="error" else None)
        host.goto(BASE); host.fill("#nick","Rania"); host.click("#create-btn")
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
        ops=pg["bo"]
        ops.on("pageerror", lambda e: errs.append("OPS:"+str(e)))
        ops.on("console", lambda m: errs.append("OPSC:"+m.text) if m.type=="error" else None)
        words=host.evaluate("window.ninocod.state.words")
        print(words)
        lens=sorted([(len(w),i,w) for i,w in enumerate(words)])
        short=lens[0]; long=lens[-1]
        print("short",short,"long",long)
        dbg=ops.evaluate("""()=>{const c=document.querySelectorAll('#board .card')[2];const w=c.querySelector('.word');const wt=c.querySelector('.wt');return {txt:c.innerText.slice(0,40), wtHTML:wt?wt.innerHTML.slice(0,60):'none', wtBox:wt?wt.getBoundingClientRect().toJSON():null, faceBox:c.querySelector('.face.front').getBoundingClientRect().toJSON(), rules:c.querySelectorAll('.wrule').length, d:[...c.querySelectorAll('.wrule')].map(n=>n.getAttribute('d'))}}""")
        print(dbg); print("ERR", errs[:6])
        print("texts", ops.evaluate("()=>[...document.querySelectorAll('#board .card .word')].map(w=>w.innerText.trim()).slice(0,8)"))
        ops.screenshot(path=OUT+"/_rule-board-before.png", clip={"x":150,"y":240,"width":640,"height":300})
        for tag,(ln,i,w) in (("short",short),("long",long)):
            c=ops.query_selector_all("#board .card")[i]
            c.screenshot(path=OUT+"/_rule-%s.png"%tag)
        spy=None
        for p in [host]+list(pg.values()):
            try:
                if p.evaluate("getComputedStyle(document.querySelector('#clue-form')).display")!="none": spy=p; break
            except Exception: pass
        print("spy found", spy is not None, "activeRole", host.evaluate("window.ninocod.state.activeRole"))
        spy.evaluate("(()=>{document.querySelector('#clue-word').value='ANIMAL';document.querySelector('#clue-count').value='3';document.querySelector('#clue-btn').click();})()")
        host.wait_for_function("window.ninocod.state.clue", timeout=8000); time.sleep(0.4)
        st=host.evaluate("window.ninocod.state")
        mine=[i for i in range(25) if st["colors"][i]==st["activeTeam"]][0]
        ops.evaluate("document.querySelectorAll('#board .card')[%d].click()"%mine); time.sleep(0.3)
        ops.evaluate("document.querySelectorAll('#board .card')[%d].click()"%mine)
        host.wait_for_function("window.ninocod.state.revealed[%d]===true"%mine, timeout=8000)
        time.sleep(0.8)
        ops.evaluate("document.querySelectorAll('#board .card')[%d].click()"%mine)
        time.sleep(0.5)
        ops.screenshot(path=OUT+"/_rule-peek.png", clip={"x":150,"y":150,"width":700,"height":420})
        print("ok")
finally:
    srv.terminate()
