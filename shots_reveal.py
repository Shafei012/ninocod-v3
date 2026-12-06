import subprocess, sys, time, socket
from playwright.sync_api import sync_playwright
BASE="http://localhost:4833"; SHOTS="/downloads/ninocod-v3/shots"
srv=subprocess.Popen([sys.executable,"-m","http.server","4833","--directory","/downloads/ninocod-v3/ui-v2"],
                     stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
t0=time.time()
while time.time()-t0<10:
    try: socket.create_connection(("127.0.0.1",4833),.3).close(); break
    except OSError: time.sleep(.2)
def wait(pg,expr,t=8000): pg.wait_for_function("window.ninocod&&window.ninocod.state&&("+expr+")",timeout=t)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(headless=True)
    ctx=b.new_context(viewport={"width":1280,"height":900})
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
    wait(spy,"window.ninocod.state.activeRole==='spy'")
    spy.fill("#clue-word","DARK"); spy.select_option("#clue-count","5"); spy.click("#clue-btn")
    wait(ops,"window.ninocod.state.activeRole==='ops'")
    st=ops.evaluate("window.ninocod.state")
    asidx=st["colors"].index("assassin")
    mine=[i for i in range(25) if st["colors"][i]==at and i!=asidx][:3]
    pick={}
    for c in ["red","blue","neutral","assassin"]:
        pick[c]=ops.evaluate("c=>[...document.querySelectorAll('.card')].findIndex(e=>e.dataset.color===c)",c)
    ops.evaluate("(()=>{for(const id of ['#winner-overlay','#winner-card']){const o=document.querySelector(id); if(o) o.style.display='none';}})()")
    ops.evaluate("()=>{}")
    ops.evaluate("p=>{for(const i of p) window.ninocod.state.revealed[i]=true; window.ninocod.render();}",list(pick.values()))
    ops.evaluate("(()=>{for(const id of ['#winner-overlay','#winner-card']){const o=document.querySelector(id); if(o) o.style.display='none';}})()")
    time.sleep(1.5)
    print(pick, ops.evaluate(f"getComputedStyle(document.querySelectorAll('.card')[{pick['red']}].querySelector('.face.back .word')).cssText.length"), ops.evaluate(f"document.querySelectorAll('.card')[{pick['red']}].querySelector('.face.back').innerHTML.slice(0,80)"))
    for c in pick: ops.query_selector_all(".card")[pick[c]].screenshot(path=f"/tmp/rv-{c}.png")
    ops.set_viewport_size({"width":390,"height":844}); time.sleep(1.2)
    for c in pick: ops.query_selector_all(".card")[pick[c]].screenshot(path=f"/tmp/rvm-{c}.png")
    b.close()
finally:
    srv.terminate()
