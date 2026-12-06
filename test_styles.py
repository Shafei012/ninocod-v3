# rotation test: every new match gets a different style set, synced to all players
import shots_round as sr
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(); srv=sr.start_server()
    try:
        pages,code=sr.build_game(ctx,[])
        S="window.ninocod.state"
        pages["rs"].click("#start-btn")
        for q in pages.values(): sr.wait_state(q,S+".phase==='game'")
        seen=[pages["rs"].evaluate(S+".style")]
        for _ in range(5):
            pages["rs"].evaluate("window.ninocod.send ? 0 : 0")
            pages["rs"].evaluate("document.querySelector('#new-game-btn') && 0")
            # finish match via assassin to reach gameover, then new game
            first=pages["rs"].evaluate(S+".activeTeam")
            spy=pages["rs" if first=="red" else "bs"]; ops=pages["ro" if first=="red" else "bo"]
            spy.fill("#clue-word","t"); spy.select_option("#clue-count","1"); spy.click("#clue-btn")
            sr.wait_state(ops,S+".activeRole==='ops'")
            i=ops.evaluate(f"()=>{S}.colors.findIndex(c=>c==='assassin')"); ops.click(f".card[data-index='{i}']")
            sr.wait_state(pages["rs"],S+".phase==='gameover'")
            pages["rs"].click("#new-game-btn")
            for q in pages.values(): sr.wait_state(q,S+".phase==='game'")
            st=[q.evaluate(S+".style") for q in pages.values()]
            assert len(set(st))==1, st
            assert st[0]!=seen[-1], (st, seen)
            assert pages["rs"].evaluate("document.body.dataset.style")==str(st[0])
            seen.append(st[0])
        print("STYLE ROTATION TEST PASSED", seen)
    finally:
        srv.terminate(); b.close()
