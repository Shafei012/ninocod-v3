import subprocess,sys,time,socket
from playwright.sync_api import sync_playwright
PORT=4877; BASE=f"http://localhost:{PORT}"
srv=subprocess.Popen([sys.executable,"-m","http.server",str(PORT),"--directory","/downloads/ninocod-v3/ui-v2"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
t0=time.time()
while time.time()-t0<10:
    try: socket.create_connection(("127.0.0.1",PORT),.3).close(); break
    except OSError: time.sleep(.2)
def wait(pg,expr,t=8000): pg.wait_for_function("window.ninocod&&window.ninocod.state&&("+expr+")",timeout=t)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(headless=True); ctx=b.new_context(viewport={"width":1280,"height":820}); host=ctx.new_page()
    errs=[]; host.on("pageerror",lambda e:errs.append(str(e)))
    host.goto(BASE); time.sleep(.6); host.fill("#nick","Rania"); host.click("#create-btn"); wait(host,"window.ninocod.state.code")
    code=host.evaluate("window.ninocod.state.code"); host.click("#seat-red-spy"); time.sleep(.2)
    for nm,seat in (("Omar","#seat-red-ops"),("Salma","#seat-blue-spy"),("Badr","#seat-blue-ops")):
        pg=ctx.new_page(); pg.goto(BASE); pg.fill("#nick",nm); pg.fill("#code-input",code); pg.click("#join-btn"); wait(pg,"window.ninocod.state"); time.sleep(.3); pg.click(seat); time.sleep(.3)
    host.click("#start-btn"); time.sleep(1.5)
    print("phase",host.evaluate("window.ninocod.state.phase"),"activeTeam",host.evaluate("window.ninocod.state.activeTeam"),"activeRole",host.evaluate("window.ninocod.state.activeRole"))
    print("me",host.evaluate("JSON.stringify(window.ninocod.state.players[window.ninocod.playerId])"))
    print("clueform display",host.eval_on_selector("#clue-form","e=>getComputedStyle(e).display"))
    print("clueword visible",host.is_visible("#clue-word"))
    print("nchips count",host.eval_on_selector_all(".nchips .chip-opt","els=>els.length"))
    print("cluecount value",host.eval_on_selector("#clue-count","e=>e.value"))
    print("errors",errs[:3])
    b.close()
finally: srv.terminate()
