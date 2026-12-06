import subprocess, sys, time, socket
from playwright.sync_api import sync_playwright
PORT=4861; BASE=f"http://localhost:{PORT}"; OUT="/downloads/ninocod-v3/ui-v2/shots"
srv=subprocess.Popen([sys.executable,"-m","http.server",str(PORT),"--directory","/downloads/ninocod-v3/ui-v2"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
t0=time.time()
while time.time()-t0<10:
    try: socket.create_connection(("127.0.0.1",PORT),.3).close(); break
    except OSError: time.sleep(.2)
tag=sys.argv[1] if len(sys.argv)>1 else "audit"
def wait(pg,expr,t=8000): pg.wait_for_function("window.ninocod&&window.ninocod.state&&("+expr+")",timeout=t)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(headless=True)
    for name,vp in (("desk",{"width":1280,"height":820}),("mob",{"width":390,"height":844})):
        ctx=b.new_context(viewport=vp,device_scale_factor=2)
        host=ctx.new_page(); host.goto(BASE); time.sleep(.8)
        host.screenshot(path=f"{OUT}/{tag}-home-{name}.png")
        host.fill("#nick","Rania"); host.click("#create-btn"); wait(host,"window.ninocod.state.code"); code=host.evaluate("window.ninocod.state.code")
        q=ctx.new_page(); q.goto(BASE); q.fill("#nick","Omar"); q.fill("#code-input",code); q.click("#join-btn"); wait(q,"window.ninocod.state")
        time.sleep(.8); host.screenshot(path=f"{OUT}/{tag}-lobby-{name}.png")
        ctx.close()
    b.close()
finally: srv.terminate()
