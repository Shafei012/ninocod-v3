import json, subprocess, sys, time, socket
from playwright.sync_api import sync_playwright
BASE="http://localhost:4839"; SHOTS="/downloads/ninocod-v3/shots"
srv=subprocess.Popen([sys.executable,"-m","http.server","4839","--directory","/downloads/ninocod-v3"],
                     stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
t0=time.time()
while time.time()-t0<10:
    try: socket.create_connection(("127.0.0.1",4839),.3).close(); break
    except OSError: time.sleep(.2)
def wait(pg,expr,t=8000): pg.wait_for_function("window.ninocod&&window.ninocod.state&&("+expr+")",timeout=t)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(headless=True)
    ctx=b.new_context(viewport={"width":1280,"height":900},device_scale_factor=2)
    pg={k:ctx.new_page() for k in ["rs","ro","bs","bo"]}
    host=pg["rs"]; host.goto(BASE+"/?theme=relic"); host.fill("#nick","Rania"); host.click("#create-btn")
    wait(host,"window.ninocod.state.code"); code=host.evaluate("window.ninocod.state.code")
    for k,nm in [("ro","Omar"),("bs","Salma"),("bo","Badr")]:
        q=pg[k]; q.goto(BASE); q.fill("#nick",nm); q.fill("#code-input",code); q.click("#join-btn"); wait(q,"window.ninocod.state")
    for q in pg.values(): wait(q,"Object.keys(window.ninocod.state.players).length===4")
    pg["rs"].click("#seat-red-spy"); pg["ro"].click("#seat-red-ops"); pg["bs"].click("#seat-blue-spy"); pg["bo"].click("#seat-blue-ops")
    for q in pg.values(): wait(q,"Object.values(window.ninocod.state.players).filter(x=>x.team&&x.role).length===4")
    host.click("#start-btn")
    for q in pg.values(): wait(q,"window.ninocod.state.phase==='game'")
    at=host.evaluate("window.ninocod.state.activeTeam")
    spy=pg["rs"] if at=="red" else pg["bs"]; ops=pg["ro"] if at=="red" else pg["bo"]
    wait(spy,"window.ninocod.state.activeRole==='spy'")
    wait(spy,"window.ninocod.state.activeRole==='spy'")
    names=json.loads(open("/downloads/ninocod-v3/themes/relic/symbols/index.json").read())
    js="""(names)=>{const cs=[...document.querySelectorAll('.card')];cs.forEach((c,k)=>{c.className='card revealed neutral';c.removeAttribute('data-peek');c.innerHTML=window.ninocod.symbolFace('neutral',['r',names[k%names.length]],k);});return cs.length}"""
    print(ops.evaluate(js,names))
    time.sleep(1.2)
    ops.screenshot(path=f"{SHOTS}/relic-neutral-board.png")
    ops.set_viewport_size({'width':390,'height':844}); time.sleep(1.2)
    ops.screenshot(path=f"{SHOTS}/relic-neutral-mobile.png")
    print(ops.evaluate("(()=>{const r=document.querySelector('.card').getBoundingClientRect();return [r.width,r.height]})()"))
    b.close()
finally:
  srv.terminate()
