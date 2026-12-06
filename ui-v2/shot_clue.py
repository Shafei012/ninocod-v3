import subprocess,sys,time,socket
from playwright.sync_api import sync_playwright
PORT=4879; BASE=f"http://localhost:{PORT}"; OUT="/downloads/ninocod-v3/ui-v2/shots"
srv=subprocess.Popen([sys.executable,"-m","http.server",str(PORT),"--directory","/downloads/ninocod-v3/ui-v2"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
t0=time.time()
while time.time()-t0<10:
    try: socket.create_connection(("127.0.0.1",PORT),.3).close(); break
    except OSError: time.sleep(.2)
def wait(pg,expr,t=8000): pg.wait_for_function("window.ninocod&&window.ninocod.state&&("+expr+")",timeout=t)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(headless=True)
    for name,vp in (("desk",{"width":1280,"height":820}),("mob",{"width":390,"height":844})):
        for attempt in range(4):
            ctx=b.new_context(viewport=vp,device_scale_factor=2); host=ctx.new_page(); host.goto(BASE); time.sleep(.5)
            host.fill("#nick","Rania"); host.click("#create-btn"); wait(host,"window.ninocod.state.code")
            code=host.evaluate("window.ninocod.state.code"); host.click("#seat-red-spy"); time.sleep(.2)
            for nm,seat in (("Omar","#seat-red-ops"),("Salma","#seat-blue-spy"),("Badr","#seat-blue-ops")):
                pg=ctx.new_page(); pg.goto(BASE); pg.fill("#nick",nm); pg.fill("#code-input",code); pg.click("#join-btn")
                wait(pg,"window.ninocod.state"); time.sleep(.25); pg.click(seat); time.sleep(.25)
            host.click("#start-btn"); time.sleep(1.2)
            if host.evaluate("window.ninocod.state.activeTeam")=="red":
                host.screenshot(path=f"{OUT}/v2r-clue-{name}.png")
                print("clue form display",host.eval_on_selector("#clue-form","e=>getComputedStyle(e).display"))
                ctx.close(); break
            ctx.close()
    b.close()
finally: srv.terminate()
