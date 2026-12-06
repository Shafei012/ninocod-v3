import time, sys, json
sys.path.insert(0,'/downloads/ninocod-v3')
from test_scenarios import start_server, room, S, wait_state, SHOTS
from playwright.sync_api import sync_playwright
srv=start_server(); out={}
try:
    with sync_playwright() as pw:
        b=pw.chromium.launch()
        ctx=b.new_context(viewport={"width":1280,"height":900}, device_scale_factor=2)
        errors=[]; pages,code=room(ctx,"en",errors)
        team=S(pages["rs"])["activeTeam"]
        spy=pages["rs" if team=="red" else "bs"]; ops=pages["ro" if team=="red" else "bo"]
        wait_state(spy,"window.ninocod.state.activeRole==='spy'")
        spy.fill("#clue-word","probe"); spy.select_option("#clue-count","9"); spy.click("#clue-btn")
        wait_state(ops,"window.ninocod.state.activeRole==='ops'")
        n=0
        for want in (team, team, team, team):
            st=S(ops)
            if st["phase"]!="game": break
            idx=[i for i in range(25) if not st["revealed"][i] and st["colors"][i]==want]
            if not idx: continue
            i=idx[0]
            ops.click(f'.card[data-index="{i}"]'); time.sleep(.12); ops.click(f'.card[data-index="{i}"]')
            time.sleep(.7); n+=1
        time.sleep(.5)
        ops.screenshot(path=f"{SHOTS}/sym-board-multi.png")
        out["revealed"]=n; out["errors"]=errors[:3]
        ctx.close(); b.close()
finally:
    srv.terminate()
print(json.dumps(out))
