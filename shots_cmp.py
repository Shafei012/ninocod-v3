import json, subprocess, sys, time, socket
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
BASE="http://localhost:4851"; SHOTS="/downloads/ninocod-v3/shots"
srv=subprocess.Popen([sys.executable,"-m","http.server","4851","--directory","/downloads/ninocod-v3/ui-v2"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
t0=time.time()
while time.time()-t0<10:
    try: socket.create_connection(("127.0.0.1",4851),.3).close(); break
    except OSError: time.sleep(.2)
SYMS=["astrolabe","assassin-ravenmask","padlock","scissors","fan","assassin-scorpion"]
ROWS=["neutral","red","blue","assassin"]
JS="""([syms,rows,theme])=>{const cs=[...document.querySelectorAll('.card')];const board=cs[0].parentElement;
board.style.gridTemplateColumns='repeat(6,1fr)';
cs.forEach((c,k)=>{ if(k>=24){c.style.display='none';return;} const col=rows[Math.floor(k/6)]; const nm=syms[k%6];
 c.className='card revealed '+col; c.removeAttribute('data-peek');
 let h=window.ninocod.symbolFace(col,['r','book'],k);
 const suf=(col!=='neutral')?'-l':'';
 h=h.replace(/src="[^"]*"/,'src="themes/'+theme+'/symbols/'+nm+suf+'.webp"'); c.innerHTML=h;});
document.querySelector('#clue-word')&&0; return board.getBoundingClientRect().toJSON()}"""
def run(theme,tag):
  with sync_playwright() as p:
    b=p.chromium.launch(headless=True)
    ctx=b.new_context(viewport={"width":1280,"height":900},device_scale_factor=2)
    pg={k:ctx.new_page() for k in ["rs","ro","bs","bo"]}
    def wait(q,expr,t=8000): q.wait_for_function("window.ninocod&&window.ninocod.state&&("+expr+")",timeout=t)
    host=pg["rs"]; host.goto(BASE+"/?theme="+theme); host.fill("#nick","R"); host.click("#create-btn")
    wait(host,"window.ninocod.state.code"); code=host.evaluate("window.ninocod.state.code")
    for k,nm in [("ro","O"),("bs","S"),("bo","B")]:
        q=pg[k]; q.goto(BASE); q.fill("#nick",nm); q.fill("#code-input",code); q.click("#join-btn"); wait(q,"window.ninocod.state")
    for q in pg.values(): wait(q,"Object.keys(window.ninocod.state.players).length===4")
    pg["rs"].click("#seat-red-spy"); pg["ro"].click("#seat-red-ops"); pg["bs"].click("#seat-blue-spy"); pg["bo"].click("#seat-blue-ops")
    for q in pg.values(): wait(q,"Object.values(window.ninocod.state.players).filter(x=>x.team&&x.role).length===4")
    host.click("#start-btn")
    for q in pg.values(): wait(q,"window.ninocod.state.phase==='game'")
    ops=pg["ro"]; time.sleep(.5)
    r=ops.evaluate(JS,[SYMS,ROWS,theme]); time.sleep(1.2)
    ops.screenshot(path=f"{SHOTS}/cmp-{tag}-board.png",clip={"x":r["x"],"y":r["y"],"width":r["width"],"height":min(r["height"],r["width"]*0.62)})
    ops.set_viewport_size({"width":390,"height":844}); time.sleep(1.2)
    r=ops.evaluate("(()=>document.querySelector('.card').parentElement.getBoundingClientRect().toJSON())()")
    ops.screenshot(path=f"{SHOTS}/cmp-{tag}-mobile.png",clip={"x":r["x"],"y":r["y"],"width":r["width"],"height":r["height"]*0.97})
    b.close()
try:
  for th in ["relic-stamp","relic-gild","relic-wash","relic-flat"]: run(th,th)
finally: srv.terminate()
