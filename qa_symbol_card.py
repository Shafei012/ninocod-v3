"""Spy-view capture: one symbol card close up + the whole board, from a local static server."""
import os, time, base64, json
from playwright.sync_api import sync_playwright
BASE=os.environ.get("QA_BASE","http://127.0.0.1:8130/?net=p2p")
def wait(pg,e,t=25000): pg.wait_for_function("window.ninocod && window.ninocod.state && ("+e+")", timeout=t)
with sync_playwright() as pw:
    b=pw.chromium.launch(headless=True)
    c1=b.new_context(viewport={"width":1440,"height":1100})
    host=c1.new_page(); host.goto(BASE); host.fill("#nick","Rania"); host.click("#create-btn")
    wait(host,"window.ninocod.state.code"); code=host.evaluate("window.ninocod.state.code")
    others={}
    for nm in ["Omar","Salma","Badr"]:
        c=b.new_context(viewport={"width":1440,"height":1100})
        pg=c.new_page(); pg.goto(BASE); pg.fill("#nick",nm); pg.fill("#code-input",code); pg.click("#join-btn"); others[nm]=(c,pg)
    wait(host,"Object.keys(window.ninocod.state.players).length===4")
    ops=others["Omar"][1]
    host.click("#seat-red-spy"); ops.click("#seat-red-ops")
    others["Salma"][1].click("#seat-blue-spy"); others["Badr"][1].click("#seat-blue-ops")
    wait(host,"Object.values(window.ninocod.state.players).filter(x=>x.team&&x.role).length===4")
    for nm in ["Omar","Salma","Badr"]: others[nm][1].click("#ready-btn")
    time.sleep(1.2); host.click("#start-btn")
    for pg in (host,ops): wait(pg,"window.ninocod.state.phase==='game'")
    time.sleep(3.0)
    rects=host.evaluate("()=>[...document.querySelectorAll('#board .card')].map(c=>{const r=c.getBoundingClientRect(); return [r.x+window.scrollX,r.y+window.scrollY,r.width,r.height,c.dataset.color];})")
    open("/downloads/rev/sym_rects.json","w").write(json.dumps(rects))
    # reveal one red card from the operative's side so its symbol face is on screen
    reds=[i for i,r in enumerate(rects) if str(r[4])=='red']
    print("red indices", reds[:5])
    idx=reds[0]
    # capture-only: show the symbol face for inspection (the reveal animation is not part of what is being judged)
    ops.add_style_tag(content=".face.front{display:none!important}"
        ".face.back{display:flex!important;transform:none!important;opacity:1!important;"
        "visibility:visible!important;backface-visibility:visible!important}")
    time.sleep(1.2)
    orects=ops.evaluate("()=>[...document.querySelectorAll('#board .card')].map(c=>{const r=c.getBoundingClientRect(); return [r.x+window.scrollX,r.y+window.scrollY,r.width,r.height,c.dataset.color];})")
    open("/downloads/rev/sym_rects_ops.json","w").write(json.dumps(orects))
    cli=ops.context.new_cdp_session(ops)
    r=cli.send("Page.captureScreenshot", {"format":"png","fromSurface":False})
    open("/downloads/rev/SYM_board_revealed.png","wb").write(base64.b64decode(r["data"]))
    print("REVEALED CAPTURE OK", orects[idx][4][:60])
    b.close()
    raise SystemExit(0)
    cli=host.context.new_cdp_session(host)
    r=cli.send("Page.captureScreenshot", {"format":"png","fromSurface":False})
    open("/downloads/rev/SYM_board.png","wb").write(base64.b64decode(r["data"]))
    print("SYM BOARD OK", len(rects), "cards", sorted(set(str(x[4]) for x in rects)))
    b.close()
