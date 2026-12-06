import subprocess, sys, time, socket, os, json
from playwright.sync_api import sync_playwright
BASE="http://localhost:4835"; OUT="/tmp/scen"; os.makedirs(OUT,exist_ok=True)
srv=subprocess.Popen([sys.executable,"-m","http.server","4835","--directory","/downloads/ninocod-v3/ui-v2"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
t0=time.time()
while time.time()-t0<10:
    try: socket.create_connection(("127.0.0.1",4835),.3).close(); break
    except OSError: time.sleep(.2)
def wait(pg,expr,t=10000): pg.wait_for_function("window.ninocod&&window.ninocod.state&&("+expr+")",timeout=t)
meta={}
def st(pg): return pg.evaluate("JSON.parse(JSON.stringify(window.ninocod.state))")
try:
  with sync_playwright() as p:
    b=p.chromium.launch(headless=True)
    ctx=b.new_context(viewport={"width":390,"height":844},device_scale_factor=2)
    names=["rs","ro","bs","bo","sp"]
    pg={k:ctx.new_page() for k in names}
    host=pg["rs"]; host.goto(BASE); host.fill("#nick","Rania"); host.click("#create-btn")
    wait(host,"window.ninocod.state.code"); code=host.evaluate("window.ninocod.state.code")
    for k,nm in [("ro","Omar"),("bs","Salma"),("bo","Badr"),("sp","Sami")]:
        q=pg[k]; q.goto(BASE); q.fill("#nick",nm); q.fill("#code-input",code); q.click("#join-btn"); wait(q,"window.ninocod.state")
    for q in pg.values(): wait(q,"Object.keys(window.ninocod.state.players).length===5")
    pg["rs"].click("#seat-red-spy"); pg["ro"].click("#seat-red-ops"); pg["bs"].click("#seat-blue-spy"); pg["bo"].click("#seat-blue-ops")
    for q in pg.values(): wait(q,"Object.values(window.ninocod.state.players).filter(x=>x.team&&x.role).length===4")
    host.click("#start-btn")
    for q in pg.values(): wait(q,"window.ninocod.state.phase==='game'")
    def hide_overlay():
        for q in pg.values(): q.evaluate("document.querySelector('#winner-overlay').classList.remove('show')")
    def shoot(tag, overlay_from=None):
        time.sleep(1.8)
        for k,q in pg.items():
            q.bring_to_front(); time.sleep(.15)
            bb=q.evaluate("(()=>{const r=document.querySelector('#board').getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()")
            y0=max(0,bb[1]-120)
            q.screenshot(path=f"{OUT}/{tag}-{k}.png",clip={"x":0,"y":y0,"width":390,"height":bb[1]+bb[3]+10-y0})
    def team_of(s): return s["activeTeam"]
    def turn(target, mode, scen):
        """play until game over. mode: 'win' target team wins; 'assassin' target loses"""
        shot_mid=False; guard=0
        while True:
            guard+=1
            if guard>12: raise SystemExit("loop")
            s=st(host)
            if s["phase"]!="game": return
            at=s["activeTeam"]
            spy=pg["rs"] if at=="red" else pg["bs"]; ops=pg["ro"] if at=="red" else pg["bo"]
            wait(spy,"window.ninocod.state.activeRole==='spy'")
            spy.fill("#clue-word","DARK"); spy.select_option("#clue-count","9" if at==target else "1"); spy.click("#clue-btn")
            wait(ops,"window.ninocod.state.activeRole==='ops'")
            s=st(ops); cols=s["colors"]
            mine=[i for i,c in enumerate(cols) if c==at and not s["revealed"][i]]
            if at!=target:
                picks=mine[:1]
            elif mode=="win":
                picks=mine
            else:
                picks=mine[:3]+[cols.index("assassin")]
            for n,i in enumerate(picks):
                for _ in range(2):
                    ops.evaluate(f"document.querySelectorAll('.card')[{i}].click()"); time.sleep(.45)
                time.sleep(.4)
                if at==target and mode=="win" and n==3 and not shot_mid:
                    shoot(f"{scen}-mid"); shot_mid=True
                if at==target and mode=="assassin" and n==2 and not shot_mid:
                    shoot(f"{scen}-mid"); shot_mid=True
            if st(host)["phase"]!="game": return
            wait(ops,"window.ninocod.state.canEndGuessing")
            ops.click("#end-guess-btn"); time.sleep(.6)
    for scen,target,mode in [("s1-redwin","red","win"),("s2-bluewin","blue","win"),("s3-blueloses","blue","assassin")]:
        turn(target,mode,scen)
        for q in pg.values(): wait(q,"window.ninocod.state.phase==='gameover'")
        time.sleep(1.2)
        s=st(host); meta[scen]={"winner":s["winner"],"reason":s["winReason"],"icons":s["icons"][:25] if s.get("icons") else None}
        pg["ro"].screenshot(path=f"{OUT}/{scen}-overlay-ro.png")
        hide_overlay(); shoot(f"{scen}-end")
        if scen!="s3-blueloses":
            host.evaluate("document.querySelector('#new-game-btn').click()")
            for q in pg.values(): wait(q,"window.ninocod.state.phase==='game'")
            time.sleep(.5)
    json.dump(meta,open(OUT+"/meta.json","w"))
    b.close()
finally:
    srv.terminate()
