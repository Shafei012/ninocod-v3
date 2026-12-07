"""Capture every screen of ui-v2 so the style can be judged screen by screen."""
import os, subprocess, sys, time, socket
from playwright.sync_api import sync_playwright

PORT = 4826
BASE = "http://localhost:%d" % PORT
OUT = "/downloads/muse-etch/screens"
os.makedirs(OUT, exist_ok=True)

def wait_port(port, timeout=10):
    t0 = time.time()
    while time.time() - t0 < timeout:
        try:
            socket.create_connection(("127.0.0.1", port), .3).close(); return True
        except OSError:
            time.sleep(.2)
    return False

def sel(page, selector, value):
    page.eval_on_selector(selector, "(e,v)=>{e.value=v;e.dispatchEvent(new Event('change',{bubbles:true}))}", str(value))

def shot(page, name, clip=None):
    page.screenshot(path=os.path.join(OUT, name), clip=clip)
    print("shot", name)

srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--directory", "/downloads/ninocod-v3/ui-v2"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
assert wait_port(PORT), "server did not start"
errors = []
try:
    with sync_playwright() as pw:
        b = pw.chromium.launch()

        # ---------- home, both languages ----------
        ctx = b.new_context(viewport={"width": 1280, "height": 950}, device_scale_factor=1)
        home = ctx.new_page()
        home.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        home.on("pageerror", lambda e: errors.append(str(e)))
        home.goto(BASE); home.fill("#nick", "Rania")
        time.sleep(0.8)
        shot(home, "01-home-en.png")
        sel(home, "#lang-select", "ar"); time.sleep(0.6)
        shot(home, "02-home-ar.png")
        sel(home, "#lang-select", "en"); time.sleep(0.4)

        # ---------- the room ----------
        pages = {k: ctx.new_page() for k in ["rs", "ro", "bs", "bo"]}
        for k, p in pages.items():
            p.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            p.on("pageerror", lambda e: errors.append(str(e)))
        host = pages["rs"]
        host.goto(BASE); host.fill("#nick", "Rania"); host.click("#create-btn")
        host.wait_for_function("window.ninocod && window.ninocod.state && window.ninocod.state.code")
        code = host.evaluate("window.ninocod.state.code")
        for k, nm in {"ro": "Omar", "bs": "Salma", "bo": "Badr"}.items():
            pg = pages[k]; pg.goto(BASE); pg.fill("#nick", nm); pg.fill("#code-input", code); pg.click("#join-btn")
            pg.wait_for_function("window.ninocod && window.ninocod.state")
        for pg in pages.values():
            pg.wait_for_function("Object.keys(window.ninocod.state.players).length===4")
        pages["rs"].click("#seat-red-spy"); pages["ro"].click("#seat-red-ops")
        pages["bs"].click("#seat-blue-spy"); pages["bo"].click("#seat-blue-ops")
        for pg in pages.values():
            pg.wait_for_function("Object.values(window.ninocod.state.players).filter(x=>x.team&&x.role).length===4")
        sel(host, "#timer-select", "300/120")
        host.wait_for_function("window.ninocod.state.timer && window.ninocod.state.timer.on===true")
        time.sleep(0.6)
        shot(host, "03-lobby-en.png")

        # ---------- the board: spymaster and operative ----------
        host.click("#start-btn")
        for pg in pages.values():
            pg.wait_for_function("window.ninocod.state.phase==='game'")
        time.sleep(0.9)
        shot(pages["rs"], "05-board-spymaster.png")
        shot(pages["bo"], "06-board-operative.png")

        # ---------- clue bar (the active team's spymaster is the one who may speak) ----------
        team = host.evaluate("window.ninocod.state.activeTeam")
        ops_pg = pages["ro"] if team == "red" else pages["bo"]
        spy_pg = None
        for pg in pages.values():
            if pg.evaluate("getComputedStyle(document.querySelector('#clue-form')).display") != "none":
                spy_pg = pg
                break
        assert spy_pg is not None, "no page shows the clue form"
        spy_pg.evaluate("(()=>{const w=document.querySelector('#clue-word');w.value='ANIMAL';"
                        "const c=document.querySelector('#clue-count');c.value='2';"
                        "document.querySelector('#clue-btn').click();})()")
        for pg in pages.values():
            pg.wait_for_function("window.ninocod.state.clue")
        time.sleep(0.6)
        shot(ops_pg, "07-clue-bar.png")
        shot(spy_pg, "07b-clue-form.png", clip={"x": 0, "y": 120, "width": 1280, "height": 140})

        # ---------- a few reveals: score bar, symbol faces, peek ----------
        s = host.evaluate("window.ninocod.state")
        reds = [i for i in range(25) if s["colors"][i] == team]
        cards = ops_pg.query_selector_all(".card")
        for i in reds[:3]:
            cards[i].click(); time.sleep(0.3); cards[i].click()
            host.wait_for_function("window.ninocod.state.revealed[%d]===true" % i)
            time.sleep(0.4)
        time.sleep(0.5)
        shot(ops_pg, "08-board-revealed.png")
        _sb = ops_pg.evaluate_handle("()=>document.querySelector('#score-red-num').closest('.panel,.scorebar,#scorebar,div').parentElement").as_element()
        _b2 = _sb.bounding_box()
        shot(ops_pg, "09-score-bar.png", clip={"x": max(0, _b2["x"] - 12), "y": max(0, _b2["y"] - 12),
                                               "width": _b2["width"] + 24, "height": _b2["height"] + 24})

        # ---------- play it out to game over ----------
        def tap(i, page):
            page.evaluate("document.querySelectorAll('#board .card')[%d].click()" % i)

        def active_pages():
            st = host.evaluate("window.ninocod.state")
            t = st["activeTeam"]
            spy = pages["bs"] if t == "blue" else pages["rs"]
            ops = pages["bo"] if t == "blue" else pages["ro"]
            return st, spy, ops

        for _ in range(40):
            st, spy, ops = active_pages()
            if st["phase"] != "game":
                break
            if st["activeRole"] == "spy":
                try:
                    spy.evaluate("(()=>{const w=document.querySelector('#clue-word');if(!w)return;"
                                 "w.value='ANIMAL';const c=document.querySelector('#clue-count');"
                                 "if(c)c.value='2';document.querySelector('#clue-btn').click();})()")
                    host.wait_for_function("window.ninocod.state.activeRole==='ops'", timeout=6000)
                except Exception:
                    pass
                continue
            cands = [i for i in range(25) if st["colors"][i] == st["activeTeam"] and not st["revealed"][i]]
            if not cands:
                break
            i = cands[0]
            tap(i, ops); time.sleep(0.25); tap(i, ops)
            try:
                host.wait_for_function("window.ninocod.state.revealed[%d]===true" % i, timeout=6000)
            except Exception:
                pass
            time.sleep(0.3)
        host.wait_for_function("window.ninocod.state.phase==='gameover'", timeout=20000)
        time.sleep(1.4)
        winner = host.evaluate("window.ninocod.state.winner")
        win = pages["rs"] if winner == "red" else pages["bs"]
        shot(win, "10-gameover.png")
        shot(win, "11-gameover-mobile.png") if False else None

        # ---------- an Arabic room (its own room: switching language in a live room resets seats) ----------
        arctx = b.new_context(viewport={"width": 1280, "height": 950})
        ar_host = arctx.new_page()
        ar_host.goto(BASE); ar_host.fill("#nick", "رانية"); ar_host.click("#create-btn")
        ar_host.wait_for_function("window.ninocod && window.ninocod.state && window.ninocod.state.code")
        ar_code = ar_host.evaluate("window.ninocod.state.code")
        ar_join = arctx.new_page()
        ar_join.goto(BASE); ar_join.fill("#nick", "سلمى"); ar_join.fill("#code-input", ar_code); ar_join.click("#join-btn")
        ar_join.wait_for_function("window.ninocod && window.ninocod.state")
        ar_p3 = arctx.new_page()
        ar_p3.goto(BASE); ar_p3.fill("#nick", "عمر"); ar_p3.fill("#code-input", ar_code); ar_p3.click("#join-btn")
        ar_p3.wait_for_function("window.ninocod && window.ninocod.state")
        ar_p4 = arctx.new_page()
        ar_p4.goto(BASE); ar_p4.fill("#nick", "بدر"); ar_p4.fill("#code-input", ar_code); ar_p4.click("#join-btn")
        ar_p4.wait_for_function("window.ninocod && window.ninocod.state")
        ar_host.wait_for_function("Object.keys(window.ninocod.state.players).length===4")
        ar_host.click("#seat-red-spy"); ar_p3.click("#seat-red-ops")
        ar_join.click("#seat-blue-spy"); ar_p4.click("#seat-blue-ops")
        ar_host.wait_for_function("Object.values(window.ninocod.state.players).filter(x=>x.team&&x.role).length===4")
        time.sleep(0.7)
        shot(ar_host, "04-lobby-ar.png")
        ar_host.click("#start-btn")
        ar_host.wait_for_function("window.ninocod.state.phase==='game'")
        time.sleep(1.0)
        shot(ar_host, "15-board-ar.png")

        # ---------- the same board on a phone ----------
        m = ctx.new_page(); m.set_viewport_size({"width": 390, "height": 844})
        m.goto(BASE); m.fill("#nick", "Mona"); time.sleep(0.7)
        shot(m, "12-home-mobile.png")
        mhost = ctx.new_page(); mhost.goto(BASE); mhost.fill("#nick", "Host"); mhost.click("#create-btn")
        mhost.wait_for_function("window.ninocod && window.ninocod.state && window.ninocod.state.code")
        mcode = mhost.evaluate("window.ninocod.state.code")
        m.fill("#code-input", mcode); m.click("#join-btn")
        m.wait_for_function("window.ninocod && window.ninocod.state && window.ninocod.state.code", timeout=8000)
        time.sleep(1.2)
        shot(m, "13-lobby-mobile.png")

        # ---------- sound toggle (the only settings control) ----------
        home.bring_to_front(); time.sleep(0.3)
        home.click("#sound-btn"); time.sleep(0.4)
        _tb = home.evaluate_handle("()=>document.querySelector('#sound-btn').parentElement").as_element()
        _bb = _tb.bounding_box()
        shot(home, "14-sound-off.png", clip={"x": max(0, _bb["x"] - 8), "y": max(0, _bb["y"] - 8),
                                             "width": _bb["width"] + 16, "height": _bb["height"] + 16})
        home.click("#sound-btn"); time.sleep(0.3)

        print("console errors:", errors[:5], "count", len(errors))
finally:
    srv.terminate()
