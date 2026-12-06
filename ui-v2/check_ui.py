import subprocess,sys,time,socket
from playwright.sync_api import sync_playwright
PORT=4875; BASE=f"http://localhost:{PORT}"
srv=subprocess.Popen([sys.executable,"-m","http.server",str(PORT),"--directory","/downloads/ninocod-v3/ui-v2"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
t0=time.time()
while time.time()-t0<10:
    try: socket.create_connection(("127.0.0.1",PORT),.3).close(); break
    except OSError: time.sleep(.2)
fails=[]
def chk(name,ok,extra=""):
    print(("PASS " if ok else "FAIL ")+name+((" :: "+str(extra)) if extra else ""))
    if not ok: fails.append(name)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(headless=True); c=b.new_context(viewport={"width":1280,"height":820}); pg=c.new_page()
    errs=[]; pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda m: errs.append(m.text) if m.type=="error" else None)
    pg.goto(BASE); time.sleep(.6)
    # pack + lang chips drive the hidden selects
    pg.click(".chips[data-for=pack-select] .chip-opt:nth-child(3)"); time.sleep(.2)
    chk("pack chip -> select", pg.eval_on_selector("#pack-select","e=>e.value")=="night", pg.eval_on_selector("#pack-select","e=>e.value"))
    # 2026-12-06: the word language defaults to Arabic (first chip) and the English chip still switches it
    chk("word language defaults to Arabic", pg.eval_on_selector("#lang-select","e=>e.value")=="ar", pg.eval_on_selector("#lang-select","e=>e.value"))
    pg.click(".chips[data-for=lang-select] .chip-opt:nth-child(2)"); time.sleep(.2)
    chk("lang chip -> select", pg.eval_on_selector("#lang-select","e=>e.value")=="en", pg.eval_on_selector("#lang-select","e=>e.value"))
    pg.click(".chips[data-for=lang-select] .chip-opt:nth-child(1)"); time.sleep(.2)
    pg.fill("#nick","Rania"); pg.click("#create-btn")
    pg.wait_for_function("window.ninocod&&window.ninocod.state&&window.ninocod.state.code",timeout=6000); time.sleep(.5)
    # timer chips drive the hidden select and the game state
    pg.click(".tchips .chip-opt:nth-child(2)"); time.sleep(.4)
    t=pg.evaluate("window.ninocod.state.timer")
    chk("timer chip -> state", bool(t) and t.get("on")==True and t.get("spy")==60 and t.get("ops")==30, t)
    pg.click(".tchips .chip-opt:nth-child(1)"); time.sleep(.3)
    t2=pg.evaluate("window.ninocod.state.timer")
    chk("timer off chip", not t2 or not t2.get("on"), t2)
    chk("no js errors", not errs, errs[:3])
    b.close()
finally: srv.terminate()
print("FAILS:",fails)
