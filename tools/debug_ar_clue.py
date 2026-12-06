import time, sys
sys.path.insert(0,'/downloads/ninocod-v3')
from test_scenarios import start_server, room, S, wait_state, BASE, SHOTS
from playwright.sync_api import sync_playwright
srv=start_server()
try:
    with sync_playwright() as pw:
        ctx=pw.chromium.launch().new_context(viewport={"width":1280,"height":900})
        errors=[]
        pages, code = room(ctx,"ar",errors)
        first=S(pages["rs"])["activeTeam"]
        spy=pages["rs" if first=="red" else "bs"]
        wait_state(spy,"window.ninocod.state.activeRole==='spy'")
        vis=spy.evaluate("""()=>{const w=document.querySelector('#clue-word'),b=document.querySelector('#clue-btn');
          const r=w?w.getBoundingClientRect():null; return {word:!!w, btn:!!b, rect:r&&[Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)],
          vis:w?getComputedStyle(w).visibility+'/'+getComputedStyle(w).display:null};}""")
        print("clue input:",vis)
        spy.screenshot(path=f"{SHOTS}/v4-ar-spy-before-clue.png")
        spy.fill("#clue-word","بحر"); spy.select_option("#clue-count","2"); spy.click("#clue-btn")
        time.sleep(0.8)
        print("clue state:",S(spy)["clue"], "err:", errors[:3])
        spy.screenshot(path=f"{SHOTS}/v4-ar-spy-after-clue.png")
        ctx.close()
finally:
    srv.terminate()
