import subprocess, sys, time, socket, glob, os
from playwright.sync_api import sync_playwright
BASE="http://localhost:4834"
srv=subprocess.Popen([sys.executable,"-m","http.server","4834","--directory","/downloads/ninocod-v3/ui-v2"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
t0=time.time()
while time.time()-t0<10:
    try: socket.create_connection(("127.0.0.1",4834),.3).close(); break
    except OSError: time.sleep(.2)
def wait(pg,expr,t=8000): pg.wait_for_function("window.ninocod&&window.ninocod.state&&("+expr+")",timeout=t)
os.system("rm -rf /tmp/rec; mkdir /tmp/rec")
try:
  with sync_playwright() as p:
    b=p.chromium.launch(headless=True)
    ctx=b.new_context(viewport={"width":390,"height":844},record_video_dir="/tmp/rec",record_video_size={"width":390,"height":844})
    mctx=ctx
    pg={k:ctx.new_page() for k in ["rs","ro","bs","bo"]}
    host=pg["rs"]; host.goto(BASE); host.fill("#nick","Rania"); host.click("#create-btn")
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
    if at!="red": print("active blue; ops is desktop"); 
    wait(spy,"window.ninocod.state.activeRole==='spy'")
    spy.fill("#clue-word","DARK"); spy.select_option("#clue-count","5"); spy.click("#clue-btn")
    wait(ops,"window.ninocod.state.activeRole==='ops'")
    st=ops.evaluate("window.ninocod.state"); mine=[i for i,c in enumerate(st["colors"]) if c==at]
    ops.bring_to_front(); time.sleep(1.5); T0=time.time(); print('T',T0)
    for _ in range(2):
        ops.evaluate(f"document.querySelectorAll('.card')[{mine[0]}].click()"); time.sleep(.5)
    time.sleep(2.0)
    ops.evaluate(f"document.querySelectorAll('.card')[{mine[0]}].click()"); time.sleep(3.6)
    ops.evaluate(f"document.querySelectorAll('.card')[{mine[0]}].click()"); time.sleep(1.2)
    ops.evaluate(f"document.querySelectorAll('.card')[{mine[0]}].click()"); time.sleep(1.0)
    ops.screenshot(path="/tmp/rec/end.png")
    print("start_offset_hint", T0)
    ops_vid=ops.video.path(); ctx.close(); print("OPSVID",ops_vid); b.close()
finally:
    srv.terminate()
