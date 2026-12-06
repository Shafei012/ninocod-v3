import time, sys, json
sys.path.insert(0,'/downloads/ninocod-v3')
from test_scenarios import start_server, room, S, wait_state, BASE, SHOTS
from playwright.sync_api import sync_playwright

def reveal(ops, spy, team, want, count=9):
    spy.fill("#clue-word","probe"); spy.select_option("#clue-count",str(count)); spy.click("#clue-btn")
    wait_state(ops,"window.ninocod.state.activeRole==='ops'")
    st=S(ops)
    idx=[i for i in range(25) if not st["revealed"][i] and st["colors"][i]==want]
    if not idx: return None
    i=idx[0]
    ops.click(f'.card[data-index="{i}"]'); time.sleep(.15); ops.click(f'.card[data-index="{i}"]')
    ops.wait_for_function(f"window.ninocod.state.revealed[{i}]===true", timeout=6000)
    return i

def cardbox(p, i, pad=6):
    return p.evaluate("""(i)=>{const c=document.querySelector('.card[data-index="'+i+'"]');const r=c.getBoundingClientRect();
        return {x:Math.round(r.x)-6,y:Math.round(r.y)-6,width:Math.round(r.width)+12,height:Math.round(r.height)+12};}""", i)

srv=start_server()
out={}
try:
    with sync_playwright() as pw:
        b=pw.chromium.launch()
        # desktop
        ctx=b.new_context(viewport={"width":1280,"height":900}, device_scale_factor=2)
        errors=[]
        pages, code = room(ctx,"en",errors)
        team=S(pages["rs"])["activeTeam"]
        spy=pages["rs" if team=="red" else "bs"]; ops=pages["ro" if team=="red" else "bo"]
        wait_state(spy,"window.ninocod.state.activeRole==='spy'")
        i_own=reveal(ops, spy, team, team)
        time.sleep(.5)
        ops.screenshot(path=f"{SHOTS}/sym-desktop-full.png")
        ops.screenshot(path=f"{SHOTS}/sym-desktop-card.png", clip=cardbox(ops,i_own))
        out["desktop_idx"]=i_own; out["team"]=team
        ctx.close()
        # mobile
        ctx2=b.new_context(viewport={"width":390,"height":844}, device_scale_factor=3, is_mobile=True, has_touch=True)
        e2=[]
        pages2, code2 = room(ctx2,"en",e2)
        team2=S(pages2["rs"])["activeTeam"]
        spy2=pages2["rs" if team2=="red" else "bs"]; ops2=pages2["ro" if team2=="red" else "bo"]
        wait_state(spy2,"window.ninocod.state.activeRole==='spy'")
        j=reveal(ops2, spy2, team2, team2)
        time.sleep(.5)
        ops2.screenshot(path=f"{SHOTS}/sym-mobile-full.png", full_page=True)
        ops2.screenshot(path=f"{SHOTS}/sym-mobile-card.png", clip=cardbox(ops2,j,4))
        out["mobile_idx"]=j; out["errors"]=errors[:4]+e2[:4]
        ctx2.close(); b.close()
finally:
    srv.terminate()
print(json.dumps(out))
