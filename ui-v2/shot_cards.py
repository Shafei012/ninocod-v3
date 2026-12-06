"""Card verification shots: clean spy board, clean ops board, revealed symbol card, end-of-match.
Prints the token values and the card rects so the colours can be checked against cardfx/elemSheetLight.png.
usage: python3 shot_cards.py <tag>"""
import subprocess,sys,time,socket,json
from playwright.sync_api import sync_playwright
PORT=4877; BASE=f"http://localhost:{PORT}"; OUT="/downloads/ninocod-v3/ui-v2/shots"
srv=subprocess.Popen([sys.executable,"-m","http.server",str(PORT),"--directory","/downloads/ninocod-v3/ui-v2"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
t0=time.time()
while time.time()-t0<10:
    try: socket.create_connection(("127.0.0.1",PORT),.3).close(); break
    except OSError: time.sleep(.2)
tag=sys.argv[1] if len(sys.argv)>1 else "cards"
def wait(pg,expr,t=8000): pg.wait_for_function("window.ninocod&&window.ninocod.state&&("+expr+")",timeout=t)
PROBE="""(()=>{const cs=getComputedStyle(document.documentElement);
 const cards=[...document.querySelectorAll('#board .card')];
 const pick=c=>{const r=c.getBoundingClientRect();const w=c.querySelector('.wfield');
   return {color:c.dataset.color,revealed:c.classList.contains('revealed'),
     cardField:getComputedStyle(c).getPropertyValue('--card-field').trim(),
     wfieldFill:w?getComputedStyle(w).fill:'',
     rect:[Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)]};};
 return {vars:{red:cs.getPropertyValue('--rv-red').trim(),blue:cs.getPropertyValue('--rv-blue').trim(),
   assassin:cs.getPropertyValue('--rv-assassin').trim(),neutral:cs.getPropertyValue('--rv-neutral').trim(),
   frame:cs.getPropertyValue('--rv-frame').trim(),rule:cs.getPropertyValue('--rv-rule').trim()},
  cards:cards.map(pick)};})()"""
try:
  with sync_playwright() as p:
    b=p.chromium.launch(headless=True)
    for name,vp in (("desk",{"width":1280,"height":820}),("mob",{"width":390,"height":844})):
        ctx=b.new_context(viewport=vp,device_scale_factor=2)
        host=ctx.new_page(); host.goto(BASE); time.sleep(.7)
        host.fill("#nick","Rania"); host.click("#create-btn"); wait(host,"window.ninocod.state.code")
        code=host.evaluate("window.ninocod.state.code")
        host.click("#seat-red-spy"); time.sleep(.2)
        for nm,seat in (("Omar","#seat-red-ops"),("Salma","#seat-blue-spy"),("Badr","#seat-blue-ops")):
            pg=ctx.new_page(); pg.goto(BASE); pg.fill("#nick",nm); pg.fill("#code-input",code); pg.click("#join-btn")
            wait(pg,"window.ninocod.state"); time.sleep(.3); pg.click(seat); time.sleep(.4)
        time.sleep(.5); host.click("#start-btn"); time.sleep(1.4)
        team=host.evaluate("window.ninocod.state.activeTeam")
        spy_pg, opsp = (host, ctx.pages[1]) if team=="red" else (ctx.pages[2], ctx.pages[3])
        # 1. clean spy board (no overlay yet)
        host.screenshot(path=f"{OUT}/{tag}-spy-{name}.png")
        print(name,"SPY",json.dumps(spy_pg.evaluate(PROBE))[:900])
        opsp.screenshot(path=f"{OUT}/{tag}-ops-{name}.png")
        print(name,"OPS",json.dumps(opsp.evaluate(PROBE))[:900])
        # 2. give a clue, reveal one red card -> symbol card
        spy_pg.fill("#clue-word","compass"); spy_pg.click(".nchips .chip-opt:nth-child(2)"); spy_pg.click("#clue-btn"); time.sleep(.9)
        red=opsp.evaluate("window.ninocod.state.colors.indexOf('red')")
        opsp.click(f"#board .card:nth-child({red+1})"); time.sleep(.25)
        opsp.click(f"#board .card:nth-child({red+1})"); time.sleep(1.3)
        opsp.screenshot(path=f"{OUT}/{tag}-revealed-{name}.png")
        try:
            r=opsp.evaluate("(()=>{const c=document.querySelector('.card.revealed');const b=c.getBoundingClientRect();return [b.x,b.y,b.width,b.height];})()")
            opsp.screenshot(path=f"{OUT}/{tag}-revealedcard-{name}.png", clip={"x":max(0,r[0]-8),"y":max(0,r[1]-8),"width":r[2]+16,"height":r[3]+16})
        except Exception as e: print("card shot skipped:",str(e)[:80])
        print(name,"REVEALED",json.dumps(opsp.evaluate(PROBE))[:500])
        # 3. hit the assassin -> end of match (unpicked cards keep the tinted word face)
        try:
            asn=opsp.evaluate("window.ninocod.state.colors.indexOf('assassin')")
            opsp.click(f"#board .card:nth-child({asn+1})", timeout=4000); time.sleep(.25)
            opsp.click(f"#board .card:nth-child({asn+1})", timeout=4000); time.sleep(1.6)
            opsp.screenshot(path=f"{OUT}/{tag}-end-{name}.png")
            print(name,"END",json.dumps(opsp.evaluate(PROBE))[:400])
        except Exception as e:
            print(name,"END skipped:",str(e)[:120])
        ctx.close()
finally:
    srv.terminate()
