import shots_round as sr
import subprocess, sys, time, os, socket
from playwright.sync_api import sync_playwright

BASE = "http://localhost:4821"
SHOTS = "/downloads/ninocod-v3/shots"
os.makedirs(SHOTS, exist_ok=True)

def wait_port(port, timeout=10):
    t0=time.time()
    while time.time()-t0<timeout:
        try:
            socket.create_connection(("127.0.0.1",port),.3).close(); return True
        except OSError: time.sleep(.2)
    return False

def start_server():
    p = subprocess.Popen([sys.executable,"-m","http.server","4821","--directory","/downloads/ninocod-v3/ui-v2"],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    assert wait_port(4821), "server did not start"
    return p

def S(page):
    return page.evaluate("window.ninocod && window.ninocod.state")

def wait_state(page, js, timeout=5000):
    page.wait_for_function(f"window.ninocod && window.ninocod.state && ({js})", timeout=timeout)

def setup_room(ctx, lang, errors):
    pages = {k: ctx.new_page() for k in ["rs","ro","bs","bo"]}
    for k,p in pages.items():
        p.on("console", lambda m: errors.append(m.text) if m.type=="error" else None)
        p.on("pageerror", lambda e: errors.append(str(e)))
    host = pages["rs"]
    host.goto(BASE); host.fill("#nick","Rania"); 
    sr.sel(host, "#lang-select", "ar" if lang=="ar" else "en")
    host.click("#create-btn")
    host.wait_for_function("window.ninocod && window.ninocod.state && window.ninocod.state.code")
    code = host.evaluate("window.ninocod.state.code")
    for k,name in [("ro","Omar"),("bs","Salma"),("bo","Badr")]:
        p=pages[k]; p.goto(BASE); p.fill("#nick",name); p.fill("#code-input",code); p.click("#join-btn")
        p.wait_for_function("window.ninocod && window.ninocod.state", timeout=5000)
    for p in pages.values():
        wait_state(p, "Object.keys(window.ninocod.state.players).length===4")
    pages["rs"].click("#seat-red-spy"); pages["ro"].click("#seat-red-ops")
    pages["bs"].click("#seat-blue-spy"); pages["bo"].click("#seat-blue-ops")
    for p in pages.values():
        wait_state(p, "Object.values(window.ninocod.state.players).filter(x=>x.team&&x.role).length===4")
    pages["rs"].screenshot(path=f"{SHOTS}/{lang}-lobby.png")
    host.click("#start-btn")
    for p in pages.values(): wait_state(p, "window.ninocod.state.phase==='game'")
    return pages, code

def play_turn(pages, team, clue_word, count, target="own", stop_after=None):
    spy = pages["rs" if team=="red" else "bs"]; ops = pages["ro" if team=="red" else "bo"]
    wait_state(spy, f"window.ninocod.state.phase==='game' && window.ninocod.state.activeTeam==='{team}' && window.ninocod.state.activeRole==='spy'")
    spy.wait_for_selector("#clue-word", state="visible", timeout=5000)
    spy.fill("#clue-word", clue_word); sr.sel(spy, "#clue-count", str(count)); spy.click("#clue-btn")
    wait_state(ops, "window.ninocod.state.activeRole==='ops'")
    clicked = 0
    while True:
        st = S(ops)
        if st["phase"]!="game" or st["activeTeam"]!=team or st["activeRole"]!="ops": break
        picks = [i for i in range(25) if not st["revealed"][i] and st["colors"][i]==(team if target=="own" else target)]
        if not picks: break
        ops.click(f'.card[data-index="{picks[0]}"]')
        time.sleep(0.15)
        ops.click(f'.card[data-index="{picks[0]}"]')
        clicked += 1
        ops.wait_for_function(f"window.ninocod.state.revealed[{picks[0]}]===true", timeout=5000)
        if stop_after and clicked>=stop_after: break
        if S(ops)["phase"]!="game" or S(ops)["activeTeam"]!=team: break
    return clicked

def cycle_test():
    errors=[]; srv=start_server()
    try:
        with sync_playwright() as pw:
            ctx = pw.chromium.launch().new_context(viewport={"width":1280,"height":900})
            pages, code = setup_room(ctx, "en", errors)
            st = S(pages["rs"]); assert st["lang"]=="en"
            assert st["colors"].count("assassin")==1 and st["colors"].count("neutral")==7
            first = st["activeTeam"]
            assert st["colors"].count(first)==9 and st["colors"].count("red" if first=="blue" else "blue")==8
            pages["rs" if first=="red" else "bs"].screenshot(path=f"{SHOTS}/en-spymaster-board.png")
            pages["ro" if first=="red" else "bo"].screenshot(path=f"{SHOTS}/en-ops-board.png")
            guard=0
            while S(pages["rs"])["phase"]=="game" and guard<12:
                guard+=1
                team = S(pages["rs"])["activeTeam"]
                play_turn(pages, team, "hint", 9, target="own")
            st = S(pages["rs"])
            assert st["phase"]=="gameover", f"game did not finish: {st['phase']}"
            assert st["winner"] in ("red","blue") and st["winReason"]=="finished"
            pages["rs"].screenshot(path=f"{SHOTS}/en-winner.png")
            # sync check: all pages agree on winner
            for p in pages.values():
                wait_state(p, "window.ninocod.state.phase==='gameover'")
                assert S(p)["winner"]==st["winner"]
            ctx.close()
        if errors: print("CONSOLE ERRORS:", errors[:8])
        assert not errors, f"console errors: {errors[:5]}"
        print("CYCLE TEST PASSED")
    finally:
        srv.terminate()

def assassin_ar_test():
    errors=[]; srv=start_server()
    try:
        with sync_playwright() as pw:
            ctx = pw.chromium.launch().new_context(viewport={"width":1280,"height":900})
            pages, code = setup_room(ctx, "ar", errors)
            for p in pages.values():
                assert p.evaluate("document.documentElement.dir")=="rtl", "dir is not rtl"
                assert p.evaluate("document.documentElement.lang")=="ar"
            card_text = pages["rs"].eval_on_selector(".card", "el=>el.textContent")
            assert any('؀' <= ch <= 'ۿ' for ch in card_text), "no arabic on cards"
            ff = pages["rs"].eval_on_selector(".card", "el=>getComputedStyle(el).fontFamily")
            assert "Cairo" in ff, f"arabic font missing: {ff}"
            first = S(pages["rs"])["activeTeam"]
            ops = pages["ro" if first=="red" else "bo"]
            # own card then voluntary end guessing
            play_turn(pages, first, "تلميح", 3, target="own", stop_after=1)
            wait_state(ops, "window.ninocod.state.canEndGuessing===true")
            assert ops.is_visible("#end-guess-btn")
            ops.screenshot(path=f"{SHOTS}/ar-ops-midgame.png")
            ops.click("#end-guess-btn")
            second = "blue" if first=="red" else "red"
            wait_state(pages["rs"], f"window.ninocod.state.activeTeam==='{second}'")
            # second team hits the assassin -> first team wins
            spy2 = pages["rs" if second=="red" else "bs"]; ops2 = pages["ro" if second=="red" else "bo"]
            spy2.fill("#clue-word","تلميح"); sr.sel(spy2, "#clue-count","1"); spy2.click("#clue-btn")
            wait_state(ops2, "window.ninocod.state.activeRole==='ops'")
            st = S(ops2); assassin = st["colors"].index("assassin")
            ops2.click(f'.card[data-index="{assassin}"]')
            time.sleep(0.15)
            ops2.click(f'.card[data-index="{assassin}"]')
            wait_state(pages["rs"], "window.ninocod.state.phase==='gameover'")
            st = S(pages["rs"])
            assert st["winner"]==first and st["winReason"]=="assassin", st
            pages["rs"].screenshot(path=f"{SHOTS}/ar-winner.png")
            ctx.close()
        if errors: print("CONSOLE ERRORS:", errors[:8])
        assert not errors, f"console errors: {errors[:5]}"
        print("ASSASSIN+AR TEST PASSED")
    finally:
        srv.terminate()


def assets_test():
    """v3 additions: pack picker changes the word pool, SFX files served, avatars render."""
    errors=[]; srv=start_server()
    try:
        with sync_playwright() as pw:
            ctx = pw.chromium.launch().new_context(viewport={"width":1280,"height":900})
            p = ctx.new_page()
            p.on("console", lambda m: errors.append(m.text) if m.type=="error" else None)
            p.on("pageerror", lambda e: errors.append(str(e)))
            p.goto(BASE)
            # sfx + avatar files exist and are served
            for f in ["deal","click","click2","select","notification","dealCard","nextRound",
                      "sendClue","revealCard","wrongGuess","assasin","win-red","win-blue","win-assassin",
                      "goodGuess","error","loss","lobby","timer","leave","copy","back"]:
                r = p.evaluate(f"fetch('sfx/{f}.mp3').then(r=>r.status)")
                assert r==200, f"sfx {f}.mp3 -> {r}"
            # (cartoon avatars/ removed 2026-12-06: the engraved medallions are the avatars)
            assert p.evaluate("typeof wordSetFor")== "function"
            classic = p.evaluate("wordSetFor('en','classic')")
            field = p.evaluate("wordSetFor('en','field')")
            allp = p.evaluate("wordSetFor('en','all')")
            assert len(classic)==25 and len(field)==25 and len(allp)==25
            assert len(set(classic))==25 and len(set(field))==25 and len(set(allp))==25
            assert not (set(field) & set(classic)), "packs overlap"
            ar = p.evaluate("wordSetFor('ar','all')")
            assert len(ar)==25 and all(any('؀'<=ch<='ۿ' for ch in w) for w in ar)
            # sound toggle works
            p.click("#sound-btn")
            assert p.evaluate("localStorage.getItem('ninocod-sound')")=="off"
            p.click("#sound-btn")
            assert p.evaluate("localStorage.getItem('ninocod-sound')")=="on"
            # room with "all" pack starts and avatars render in lobby
            p.fill("#nick","Rania"); sr.sel(p, "#pack-select","all"); p.click("#create-btn")
            p.wait_for_function("window.ninocod && window.ninocod.state")
            assert p.evaluate("window.ninocod.state.pack")=="all"
            w = p.evaluate("window.ninocod.state.words.length")
            assert w==25
            # 2026-12-06: the cartoon avatars were removed (Shafei's decision); the lobby now
            # renders an engraved symbol medallion per player. Check that instead.
            p.wait_for_selector(".medal img", timeout=3000)
            nat = p.eval_on_selector(".medal img", "el=>el.complete && el.naturalWidth>0")
            assert nat, "medallion image did not load"
            p.screenshot(path=f"{SHOTS}/en-home-v3.png")
            ctx.close()
        if errors: print("CONSOLE ERRORS:", errors[:8])
        assert not errors, f"console errors: {errors[:5]}"
        print("ASSETS TEST PASSED")
    finally:
        srv.terminate()

if "--cycle" in sys.argv: cycle_test()
elif "--assassin-ar" in sys.argv: assassin_ar_test()
elif "--assets" in sys.argv: assets_test()
else: cycle_test(); assassin_ar_test(); assets_test()
