import time, sys, json
sys.path.insert(0,'/downloads/ninocod-v3')
from test_scenarios import start_server, room, S, wait_state, SHOTS
from playwright.sync_api import sync_playwright
def box(p,i,pad=6):
    return p.evaluate("""(i)=>{const c=document.querySelector('.card[data-index="'+i+'"]');const r=c.getBoundingClientRect();
        return {x:Math.round(r.x)-6,y:Math.round(r.y)-6,width:Math.round(r.width)+12,height:Math.round(r.height)+12};}""", i)
srv=start_server(); res={}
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
        for want in ("neutral","assassin"):
            st=S(ops); idx=[i for i in range(25) if not st["revealed"][i] and st["colors"][i]==want]
            if not idx: continue
            i=idx[0]
            ops.click(f'.card[data-index="{i}"]'); time.sleep(.15); ops.click(f'.card[data-index="{i}"]')
            ops.wait_for_function(f"window.ninocod.state.revealed[{i}]===true", timeout=6000)
            time.sleep(.6)
            ops.screenshot(path=f"{SHOTS}/sym-{want}-card.png", clip=box(ops,i))
            res[want]=i
            if want=="assassin": break
            # assassin ends the game, so capture the board first
            ops.screenshot(path=f"{SHOTS}/sym-desktop-mixed.png")
        res["errors"]=errors[:3]
        ctx.close(); b.close()
finally:
    srv.terminate()
print(json.dumps(res))
