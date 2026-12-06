import shots_round as sr
import subprocess, sys, time, os, socket
from playwright.sync_api import sync_playwright

BASE = "http://localhost:4822"
SHOTS = "/downloads/ninocod-v3/shots"
os.makedirs(SHOTS, exist_ok=True)
BUGS = []

def note(cond, bug):
    if not cond:
        BUGS.append(bug); print("BUG:", bug)

def wait_port(port, timeout=10):
    t0=time.time()
    while time.time()-t0<timeout:
        try:
            socket.create_connection(("127.0.0.1",port),.3).close(); return True
        except OSError: time.sleep(.2)
    return False

def start_server():
    p = subprocess.Popen([sys.executable,"-m","http.server","4822","--directory","/downloads/ninocod-v3/ui-v2"],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    assert wait_port(4822), "server did not start"
    return p

def S(page):
    return page.evaluate("window.ninocod && window.ninocod.state")

def wait_state(page, js, timeout=5000):
    page.wait_for_function(f"window.ninocod && window.ninocod.state && ({js})", timeout=timeout)

def room(ctx, lang, errors, names=("Rania","Omar","Salma","Badr")):
    pages = {k: ctx.new_page() for k in ["rs","ro","bs","bo"]}
    for k,p in pages.items():
        p.on("console", lambda m: errors.append(m.text) if m.type=="error" else None)
        p.on("pageerror", lambda e: errors.append(str(e)))
    host = pages["rs"]
    host.goto(BASE); host.fill("#nick",names[0])
    sr.sel(host, "#lang-select", "ar" if lang=="ar" else "en")
    host.click("#create-btn")
    host.wait_for_function("window.ninocod && window.ninocod.state && window.ninocod.state.code")
    code = host.evaluate("window.ninocod.state.code")
    for k,name in zip(["ro","bs","bo"],names[1:]):
        p=pages[k]; p.goto(BASE); p.fill("#nick",name); p.fill("#code-input",code); p.click("#join-btn")
        p.wait_for_function("window.ninocod && window.ninocod.state", timeout=5000)
    for p in pages.values():
        wait_state(p, "Object.keys(window.ninocod.state.players).length===4")
    pages["rs"].click("#seat-red-spy"); pages["ro"].click("#seat-red-ops")
    pages["bs"].click("#seat-blue-spy"); pages["bo"].click("#seat-blue-ops")
    for p in pages.values():
        wait_state(p, "Object.values(window.ninocod.state.players).filter(x=>x.team&&x.role).length===4")
    host.click("#start-btn")
    for p in pages.values(): wait_state(p, "window.ninocod.state.phase==='game'")
    return pages, code

def clue(pages, team, word="hint", count=2):
    spy = pages["rs" if team=="red" else "bs"]
    wait_state(spy, f"window.ninocod.state.activeTeam==='{team}' && window.ninocod.state.activeRole==='spy'")
    spy.fill("#clue-word", word); sr.sel(spy, "#clue-count", str(count)); spy.click("#clue-btn")

def guess_own(pages, team, n=1):
    ops = pages["ro" if team=="red" else "bo"]
    wait_state(ops, "window.ninocod.state.activeRole==='ops'")
    for _ in range(n):
        st = S(ops)
        picks = [i for i in range(25) if not st["revealed"][i] and st["colors"][i]==team]
        if not picks: break
        ops.click(f'.card[data-index="{picks[0]}"]')
        time.sleep(0.15)
        ops.click(f'.card[data-index="{picks[0]}"]')
        ops.wait_for_function(f"window.ninocod.state.revealed[{picks[0]}]===true", timeout=5000)

def m3_early_end(ctx, errors):
    """M3 EN: clue 2, one own guess, end guessing early -> turn passes."""
    pages, code = room(ctx, "en", errors)
    first = S(pages["rs"])["activeTeam"]
    clue(pages, first, "hint", 2)
    guess_own(pages, first, 1)
    ops = pages["ro" if first=="red" else "bo"]
    wait_state(ops, "window.ninocod.state.canEndGuessing===true")
    ops.click("#end-guess-btn")
    second = "blue" if first=="red" else "red"
    try:
        wait_state(pages["rs"], f"window.ninocod.state.activeTeam==='{second}'")
        st = S(pages["rs"])
        note(st["guessesLeft"]==0 and st["clue"] is None, "M3: clue/guesses not reset after early end")
    except Exception:
        note(False, "M3: turn did not pass after early end guessing")
    for p in pages.values(): p.close()
    print("M3 early-end done")

def m4_leave(ctx, errors):
    """M4 EN: a player leaves mid-game; others keep playing; the leaver gets no crash."""
    pages, code = room(ctx, "en", errors)
    first = S(pages["rs"])["activeTeam"]
    leaver_key = "bo"
    leaver = pages[leaver_key]
    leaver.click("#leave-btn")
    leaver.wait_for_load_state("load")
    time.sleep(1)
    for k in ["rs","ro","bs"]:
        try:
            wait_state(pages[k], "Object.keys(window.ninocod.state.players).length===3")
        except Exception:
            note(False, "M4: remaining tabs still see 4 players after leave")
    # game must continue: play a turn with remaining players
    try:
        clue(pages, first, "hint", 1)
        st = S(pages["rs"])
        note(st["clue"] is not None, "M4: clue missing after a leave")
    except Exception as e:
        note(False, f"M4: game stuck after player leave: {e}")
    for k in ["rs","ro","bs"]: pages[k].close()
    leaver.close()
    print("M4 leave done")

def m5_refresh(ctx, errors):
    """M5 EN: ops refreshes mid-game. Expectation: should be able to get back into the room."""
    pages, code = room(ctx, "en", errors)
    first = S(pages["rs"])["activeTeam"]
    ops_key = "ro" if first=="red" else "bo"
    ops = pages[ops_key]
    ops.reload(); ops.wait_for_load_state("load")
    time.sleep(1.5)
    st = S(ops)
    note(st is not None and st.get("code")==code, "M5: after refresh the player is dropped out of the room (no rejoin)")
    if st and st.get("players"):
        me = ops.evaluate("window.ninocod.state.players[window.ninocod.playerId] || null")
        note(me is not None, "M5: after refresh the player id is a ghost (old seat held by dead id)")
    # host refresh: room must survive
    host = pages["rs"]
    host.reload(); host.wait_for_load_state("load")
    time.sleep(1.5)
    hst = S(host)
    note(hst is not None and hst.get("phase")=="game", "M5: after host refresh the room is dead (state gone)")
    if hst and hst.get("phase")=="game":
        try:
            clue(pages, first, "hint", 1)
        except Exception:
            note(False, "M5: game cannot continue after host refresh")
    for p in pages.values():
        try: p.close()
        except Exception: pass
    print("M5 refresh done")

def m6_newgame(ctx, errors):
    """M6 AR: finish by assassin, then new game keeps lang+pack and clears the board."""
    pages, code = room(ctx, "ar", errors)
    first = S(pages["rs"])["activeTeam"]
    second = "blue" if first=="red" else "red"
    clue(pages, first, "تلميح", 1)
    ops = pages["ro" if first=="red" else "bo"]
    wait_state(ops, "window.ninocod.state.activeRole==='ops'")
    st = S(ops); assassin = st["colors"].index("assassin")
    ops.click(f'.card[data-index="{assassin}"]')
    time.sleep(0.15)
    ops.click(f'.card[data-index="{assassin}"]')
    wait_state(pages["rs"], "window.ninocod.state.phase==='gameover'")
    pages["rs"].click("#new-game-btn")
    for p in pages.values():
        wait_state(p, "window.ninocod.state.phase==='game'")
    st = S(pages["rs"])
    note(st["lang"]=="ar", "M6: language lost after new game")
    note(st["pack"]=="classic", "M6: pack lost after new game")
    note(sum(st["revealed"])==0, "M6: revealed not cleared after new game")
    note(len(set(st["words"]))==25, "M6: new board does not have 25 unique words")
    n_icons = pages["rs"].evaluate("document.querySelectorAll('#board .face-icon').length")
    note(n_icons==0, f"M6: {n_icons} stale reveal icons after new game")
    note(pages["rs"].evaluate("document.documentElement.dir")=="rtl", "M6: dir not rtl after new game")
    pages["rs"].screenshot(path=f"{SHOTS}/ar-newgame.png")
    for p in pages.values(): p.close()
    print("M6 newgame done")

def m7_host_migration(ctx, errors):
    """M7 EN: host tab closes mid-game; another tab must take over and the game continues."""
    pages, code = room(ctx, "en", errors)
    pages["rs"].close()  # host tab dies
    time.sleep(0.5)
    sp5 = ctx.new_page()
    sp5.on("pageerror", lambda e: errors.append(str(e)))
    sp5.goto(BASE); sp5.fill("#nick","Mona"); sp5.fill("#code-input",code); sp5.click("#join-btn")
    try:
        sp5.wait_for_function("window.ninocod && window.ninocod.state", timeout=15000)
        wait_state(sp5, "Object.keys(window.ninocod.state.players).length===5", timeout=15000)
    except Exception:
        note(False, "M7: no host migration after host tab closed (joiner never got state)")
        for p in [pages['ro'],pages['bs'],pages['bo'],sp5]:
            try: p.close()
            except Exception: pass
        return
    alive = [pages["ro"], pages["bs"], pages["bo"], sp5]
    time.sleep(1)
    hosts = [p.evaluate("window.ninocod.isHost") for p in alive]
    note(hosts.count(True)==1, f"M7: expected exactly 1 new host, got {hosts.count(True)}")
    st = S(alive[0])
    if st and st["phase"]=="game" and st["activeTeam"]!="red":  # red spy tab (rs) is closed
        team = st["activeTeam"]
        try:
            clue(pages, team, "hint", 1)
            wait_state(alive[0], "window.ninocod.state.clue!==null")
        except Exception:
            note(False, "M7: game did not continue after migration")
    for p in alive:
        try: p.close()
        except Exception: pass
    print("M7 host-migration done")

def m9_invalid_inputs(ctx, errors):
    """M9 EN: invalid clues and a wrong room code are rejected with a toast, nothing breaks."""
    pages, code = room(ctx, "en", errors)
    first = S(pages["rs"])["activeTeam"]
    spy = pages["rs" if first=="red" else "bs"]
    wait_state(spy, "window.ninocod.state.activeRole==='spy'")
    spy.fill("#clue-word", "two words"); sr.sel(spy, "#clue-count","2"); spy.click("#clue-btn")
    spy.wait_for_selector("#err", state="visible", timeout=3000)
    st = S(pages["rs"]); note(st["clue"] is None, "M9: two-word clue accepted")
    spy.fill("#clue-word", "   "); spy.click("#clue-btn")
    st = S(pages["rs"]); note(st["clue"] is None, "M9: blank clue accepted")
    clue(pages, first, "hint", 1)
    wait_state(pages["rs"], "window.ninocod.state.clue!==null")
    p5 = ctx.new_page(); p5.goto(BASE); p5.fill("#nick","Mona"); p5.fill("#code-input","ZZZZ"); p5.click("#join-btn")
    try:
        p5.wait_for_selector("#err", state="visible", timeout=4000)
    except Exception:
        note(False, "M9: wrong room code gave no error toast")
    p5.close()
    for p in pages.values(): p.close()
    print("M9 invalid-inputs done")

def m10_role_violations(ctx, errors):
    """M10 EN: role and turn violations are ignored: spy cannot guess, ops cannot click off-turn, double guess ignored."""
    pages, code = room(ctx, "en", errors)
    first = S(pages["rs"])["activeTeam"]
    second = "blue" if first=="red" else "red"
    spy = pages["rs" if first=="red" else "bs"]; ops = pages["ro" if first=="red" else "bo"]
    ops2 = pages["ro" if second=="red" else "bo"]
    clue(pages, first, "hint", 2)
    wait_state(ops, "window.ninocod.state.activeRole==='ops'")
    rev_before = S(pages["rs"])["revealed"].count(True)
    spy.click('.card[data-index="0"]', force=True)
    time.sleep(0.7)
    note(S(pages["rs"])["revealed"].count(True)==rev_before, "M10: spy guess was accepted")
    ops2.evaluate("document.querySelector('.card').click()")
    time.sleep(0.7)
    note(S(pages["rs"])["revealed"].count(True)==rev_before, "M10: off-turn guess was accepted")
    st = S(ops); pick = [i for i in range(25) if not st["revealed"][i] and st["colors"][i]==first][0]
    ops.click(f'.card[data-index="{pick}"]')
    time.sleep(0.15)
    ops.click(f'.card[data-index="{pick}"]')
    ops.wait_for_function(f"window.ninocod.state.revealed[{pick}]===true", timeout=5000)
    cnt = S(pages["rs"])["revealed"].count(True)
    ops.evaluate(f"document.querySelector('.card[data-index=\"{pick}\"]').click()")
    time.sleep(0.7)
    note(S(pages["rs"])["revealed"].count(True)==cnt, "M10: double guess on revealed card changed state")
    for p in pages.values(): p.close()
    print("M10 role-violations done")

def main():
    errors=[]; srv=start_server()
    try:
        with sync_playwright() as pw:
            ctx = pw.chromium.launch().new_context(viewport={"width":1280,"height":900})
            for fn in (m3_early_end, m4_leave, m5_refresh, m6_newgame, m7_host_migration, m9_invalid_inputs, m10_role_violations):
                try: fn(ctx, errors)
                except Exception as e:
                    note(False, f"{fn.__name__} crashed: {type(e).__name__}: {e}")
            ctx.close()
        real_errors = [e for e in errors if "favicon" not in e]
        if real_errors: print("CONSOLE ERRORS:", real_errors[:8])
        print("BUG COUNT:", len(BUGS))
        for b in BUGS: print(" -", b)
        if not BUGS and not real_errors: print("SCENARIOS ALL CLEAN")
    finally:
        srv.terminate()

if __name__ == "__main__": main()
