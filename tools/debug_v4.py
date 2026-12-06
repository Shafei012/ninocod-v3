import subprocess, sys, time, os, socket, json
from playwright.sync_api import sync_playwright

BASE = "http://localhost:4823"
SHOTS = "/downloads/ninocod-v3/shots"

def wait_port(port, timeout=10):
    t0 = time.time()
    while time.time() - t0 < timeout:
        try:
            socket.create_connection(("127.0.0.1", port), .3).close(); return True
        except OSError:
            time.sleep(.2)
    return False

srv = subprocess.Popen([sys.executable, "-m", "http.server", "4823", "--directory", "/downloads/ninocod-v3/ui-v2"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
assert wait_port(4823)

def wait(pg, expr, timeout=8000):
    pg.wait_for_function("window.ninocod && window.ninocod.state && (" + expr + ")", timeout=timeout)

try:
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        pages = {k: ctx.new_page() for k in ["rs", "ro", "bs", "bo"]}
        host = pages["rs"]
        host.goto(BASE); host.fill("#nick", "Rania"); host.click("#create-btn")
        wait(host, "window.ninocod.state.code")
        code = host.evaluate("window.ninocod.state.code")
        for k, nm in [("ro", "Omar"), ("bs", "Salma"), ("bo", "Badr")]:
            pg = pages[k]; pg.goto(BASE); pg.fill("#nick", nm); pg.fill("#code-input", code); pg.click("#join-btn")
            wait(pg, "window.ninocod.state")
        for pg in pages.values():
            wait(pg, "Object.keys(window.ninocod.state.players).length===4")
        pages["rs"].click("#seat-red-spy"); pages["ro"].click("#seat-red-ops")
        pages["bs"].click("#seat-blue-spy"); pages["bo"].click("#seat-blue-ops")
        for pg in pages.values():
            wait(pg, "Object.values(window.ninocod.state.players).filter(x=>x.team&&x.role).length===4")
        host.click("#start-btn")
        for pg in pages.values():
            wait(pg, "window.ninocod.state.phase==='game'")

        team = host.evaluate("window.ninocod.state.activeTeam")
        spy = pages["rs"] if team == "red" else pages["bs"]
        ops = pages["ro"] if team == "red" else pages["bo"]
        spy.wait_for_selector("#clue-word", state="visible")
        spy.fill("#clue-word", "TEST"); spy.click("#clue-btn")
        wait(ops, "window.ninocod.state.activeRole==='ops'")
        cards = ops.query_selector_all(".card")
        cards[0].click(); time.sleep(.3); cards[0].click(); time.sleep(1.0)
        info = ops.evaluate("""() => {
          const out={count:document.querySelectorAll('.card.revealed').length};
          const c=document.querySelector('.card.revealed');
          if(!c) return {none:true};
          const R=e=>{ if(!e) return null; const r=e.getBoundingClientRect(); const cs=getComputedStyle(e);
            return {w:Math.round(r.width),h:Math.round(r.height),x:Math.round(r.x),y:Math.round(r.y),
                    disp:cs.display,pos:cs.position,op:cs.opacity,vis:cs.visibility,tf:cs.transform.slice(0,40)}; };
          out.card=R(c);
          out.inner=R(c.querySelector('.card-inner'));
          out.front=R(c.querySelector('.face.front'));
          out.back=R(c.querySelector('.face.back'));
          out.wrap=R(c.querySelector('.symwrap'));
          out.frame=R(c.querySelector('.symframe'));
          out.art=R(c.querySelector('.symart'));
          out.word=R(c.querySelector('.face.back .word'));
          out.className=c.className;
          out.inBoard=!!c.closest('#board');
          return out;
        }""")
        print(json.dumps(info, indent=1))
        box = ops.evaluate("""() => { const c=document.querySelector('.card.revealed'); const r=c.getBoundingClientRect();
            return {x:Math.round(r.x)-6,y:Math.round(r.y)-6,width:Math.round(r.width)+12,height:Math.round(r.height)+12}; }""")
        ops.screenshot(path=f"{SHOTS}/v4-card-zoom.png", clip=box)
        b.close()
finally:
    srv.terminate()
