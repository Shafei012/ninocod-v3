import subprocess, sys, time, socket
from playwright.sync_api import sync_playwright
BASE="http://localhost:4837"; SHOTS="/downloads/ninocod-v3/shots"
srv=subprocess.Popen([sys.executable,"-m","http.server","4837","--directory","/downloads/ninocod-v3"],
                     stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
t0=time.time()
while time.time()-t0<10:
    try: socket.create_connection(("127.0.0.1",4837),.3).close(); break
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
    spy.fill("#clue-word","DARK"); spy.select_option("#clue-count","5"); spy.click("#clue-btn")
    wait(ops,"window.ninocod.state.activeRole==='ops'")
    st=ops.evaluate("window.ninocod.state")
    asidx=st["colors"].index("assassin")
    mine=[i for i in range(25) if st["colors"][i]==at and i!=asidx][:3]
    def click(i,times=2,gap=.45):
        for _ in range(times):
            ops.evaluate(f"document.querySelectorAll('.card')[{i}].click()"); time.sleep(gap)
    for i in mine: click(i)
    time.sleep(.6)
    ops.screenshot(path=f"{SHOTS}/relic-board.png"); spy.screenshot(path=f"{SHOTS}/relic-spy.png"); ops.set_viewport_size({'width':390,'height':844}); time.sleep(1); ops.screenshot(path=f"{SHOTS}/relic-mobile-unrev.png"); ops.set_viewport_size({'width':1280,'height':900}); time.sleep(.8)
    print("revealed before", ops.evaluate("window.ninocod.state.revealed.filter(Boolean).length"))
    click(asidx); time.sleep(1.0)
    print("assassin idx",asidx,"icon",ops.evaluate(f"window.ninocod.state.icons[{asidx}]"),"phase",ops.evaluate("window.ninocod.state.phase"))
    ops.evaluate("(()=>{const o=document.querySelector('#winner-overlay'); if(o){o.style.display='none';} const c=document.querySelector('#winner-card'); if(c) c.style.display='none';})()")
    time.sleep(.4)
    ops.screenshot(path=f"{SHOTS}/relic-after.png")
    ops.query_selector_all(".card")[asidx].screenshot(path=f"{SHOTS}/relic-card.png")
    ops.set_viewport_size({"width":390,"height":844}); time.sleep(1.2)
    ops.screenshot(path=f"{SHOTS}/relic-mobile.png")
    ops.query_selector_all(".card")[asidx].screenshot(path=f"{SHOTS}/relic-card-mobile.png")
    b.close()
finally:
    srv.terminate()
