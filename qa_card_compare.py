"""Capture four word cards from the published site via CDP (page.screenshot returns blank frames here)."""
import time, base64
from playwright.sync_api import sync_playwright
import os
BASE=os.environ.get("QA_BASE","https://shafei012.github.io/ninocod-v3/ui-v2/?net=p2p")
WORDS=[("BAKER",None),("SAXOPHONE",None),("TORCH",None),("أسطرلاب","ar")]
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
    for n,(w,mode) in enumerate(WORDS):
        ops.evaluate("""([i,word,mode])=>{const c=document.querySelectorAll('#board .card')[i];
          const el=c.querySelector('.word'), wt=el.querySelector('.wt');
          if(wt&&wt.firstChild){wt.firstChild.nodeValue=word; wt.__node=wt.firstChild; wt.__txt=word;} else el.textContent=word;
          if(mode==='ar'){el.setAttribute('dir','rtl'); el.setAttribute('lang','ar');} else {el.setAttribute('dir','ltr'); el.setAttribute('lang','en');}
          window.dispatchEvent(new Event('resize'));}""",[n,w,mode])
    time.sleep(1.0)
    cli=ops.context.new_cdp_session(ops)
    for n in range(4):
        ops.evaluate("(i)=>{const cs=[...document.querySelectorAll('#board .card')]; cs.forEach((c,j)=>{c.style.visibility=(j===i?'visible':'hidden')}); cs[i].scrollIntoView({block:'center'});}", n)
        time.sleep(0.5)
        bb=ops.evaluate("(i)=>{const c=document.querySelectorAll('#board .card')[i]; const r=c.getBoundingClientRect(); return [r.x+window.scrollX,r.y+window.scrollY,r.width,r.height];}", n)
        r=cli.send("Page.captureScreenshot", {"format":"png","fromSurface":False})
        open("/downloads/rev/FRAME_%d.png"%n,"wb").write(base64.b64decode(r["data"]))
        print("RECT", n, [round(v) for v in bb])
        print("card",n,WORDS[n][0],[round(v) for v in bb])
    # put every card back before the board shot: leaving the harness' visibility flags on is what made the
    # previous board image look broken (24 cards hidden, only the last one visible)
    ops.evaluate("()=>{document.querySelectorAll('#board .card').forEach(c=>{c.style.visibility='visible';})}")
    time.sleep(0.6)
    import json
    rects=ops.evaluate("()=>[...document.querySelectorAll('#board .card')].map(c=>{const r=c.getBoundingClientRect(); return [r.x+window.scrollX,r.y+window.scrollY,r.width,r.height];})")
    open("/downloads/rev/card_rects.json","w").write(json.dumps(rects))
    r=cli.send("Page.captureScreenshot", {"format":"png","fromSurface":False})
    open("/downloads/rev/LIVE_board_cdp1.png","wb").write(base64.b64decode(r["data"]))
    print("BOARD OK", len(rects), "cards")
    b.close()
