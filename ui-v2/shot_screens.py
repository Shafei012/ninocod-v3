import subprocess,sys,time,socket
from playwright.sync_api import sync_playwright
PORT=4873; BASE=f"http://localhost:{PORT}"; OUT="/downloads/ninocod-v3/ui-v2/shots"
srv=subprocess.Popen([sys.executable,"-m","http.server",str(PORT),"--directory","/downloads/ninocod-v3/ui-v2"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
t0=time.time()
while time.time()-t0<10:
    try: socket.create_connection(("127.0.0.1",PORT),.3).close(); break
    except OSError: time.sleep(.2)
tag=sys.argv[1] if len(sys.argv)>1 else "scr"
def wait(pg,expr,t=8000): pg.wait_for_function("window.ninocod&&window.ninocod.state&&("+expr+")",timeout=t)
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
        time.sleep(.5)
        host.screenshot(path=f"{OUT}/{tag}-lobby4-{name}.png")
        ctx2=b.new_context(viewport=vp,device_scale_factor=2); solo=ctx2.new_page(); solo.goto(BASE); time.sleep(.5)
        solo.fill("#nick","Rania"); solo.click("#create-btn"); wait(solo,"window.ninocod.state.code"); time.sleep(.6)
        solo.screenshot(path=f"{OUT}/{tag}-lobby-empty-{name}.png"); ctx2.close()
        host.click("#start-btn"); time.sleep(1.2)
        try:
            team=host.evaluate("window.ninocod.state.activeTeam")
            spy_pg, opsp = (host, ctx.pages[1]) if team=="red" else (ctx.pages[2], ctx.pages[3])
            spy_pg.fill("#clue-word","compass"); spy_pg.click(".nchips .chip-opt:nth-child(2)"); spy_pg.click("#clue-btn"); time.sleep(.9)
            red=opsp.evaluate("window.ninocod.state.colors.indexOf('red')")
            asn=opsp.evaluate("window.ninocod.state.colors.indexOf('assassin')")
            opsp.click(f"#board .card:nth-child({red+1})"); time.sleep(.25); opsp.click(f"#board .card:nth-child({red+1})"); time.sleep(1.0)
            opsp.click(f"#board .card:nth-child({asn+1})"); time.sleep(.25); opsp.click(f"#board .card:nth-child({asn+1})"); time.sleep(1.4)
        except Exception as e: print("play step skipped:",e)
        host.screenshot(path=f"{OUT}/{tag}-game-spy-{name}.png")
        ops=ctx.pages[1]; ops.screenshot(path=f"{OUT}/{tag}-game-ops-{name}.png")
        host.screenshot(path=f"{OUT}/{tag}-win-{name}.png")
        ctx.close()
    b.close()
finally: srv.terminate()
print("ok")
