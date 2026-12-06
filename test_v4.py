import shots_round as sr
import subprocess, sys, time, os, socket
from playwright.sync_api import sync_playwright

BASE = "http://localhost:4822"
SHOTS = "/downloads/ninocod-v3/shots"
os.makedirs(SHOTS, exist_ok=True)
fails = []

def check(name, ok, extra=""):
    print(("PASS " if ok else "FAIL ") + name + ((" :: " + str(extra)) if extra else ""))
    if not ok: fails.append(name)

def wait_port(port, timeout=10):
    t0 = time.time()
    while time.time() - t0 < timeout:
        try:
            socket.create_connection(("127.0.0.1", port), .3).close(); return True
        except OSError:
            time.sleep(.2)
    return False

srv = subprocess.Popen([sys.executable, "-m", "http.server", "4822", "--directory", "/downloads/ninocod-v3/ui-v2"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
assert wait_port(4822), "server did not start"

def st(pg):
    return pg.evaluate("window.ninocod && window.ninocod.state")

def wait(pg, expr, timeout=8000):
    pg.wait_for_function("window.ninocod && window.ninocod.state && (" + expr + ")", timeout=timeout)

try:
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        errors = []
        pages = {k: ctx.new_page() for k in ["rs", "ro", "bs", "bo"]}
        for k, pg in pages.items():
            pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errors.append(str(e)))

        host = pages["rs"]
        host.goto(BASE)
        host.fill("#nick", "Rania")
        host.click("#create-btn")
        wait(host, "window.ninocod.state.code")
        code = host.evaluate("window.ninocod.state.code")
        print("room", code)

        for k, nm in [("ro", "Omar"), ("bs", "Salma"), ("bo", "Badr")]:
            pg = pages[k]; pg.goto(BASE); pg.fill("#nick", nm); pg.fill("#code-input", code); pg.click("#join-btn")
            wait(pg, "window.ninocod.state")
        for pg in pages.values():
            wait(pg, "Object.keys(window.ninocod.state.players).length===4")

        pages["rs"].click("#seat-red-spy"); pages["ro"].click("#seat-red-ops")
        pages["bs"].click("#seat-blue-spy"); pages["bo"].click("#seat-blue-ops")
        for pg in pages.values():
            wait(pg, "Object.values(window.ninocod.state.players).filter(x=>x.team&&x.role).length===4")

        # timer: host sets 60/30 in the lobby
        sr.sel(host, "#timer-select", "60/30")
        wait(host, "window.ninocod.state.timer && window.ninocod.state.timer.on===true")
        check("timer setting reaches state", st(host)["timer"]["spy"] == 60 and st(host)["timer"]["ops"] == 30, st(host)["timer"])
        pages["ro"].screenshot(path=f"{SHOTS}/v4-lobby-timer.png")

        host.click("#start-btn")
        for pg in pages.values():
            wait(pg, "window.ninocod.state.phase==='game'")
        check("deadline set on start", bool(st(host)["deadline"]), st(host)["deadline"])
        check("timer pill visible", pages["rs"].is_visible("#timer-pill"))
        t1 = pages["rs"].inner_text("#timer-pill")
        time.sleep(1.4)
        t2 = pages["rs"].inner_text("#timer-pill")
        check("timer counts down", t1 != t2, f"{t1} -> {t2}")
        pages["rs"].screenshot(path=f"{SHOTS}/v4-spymaster-timer.png")

        # clue
        spy = pages["rs"] if st(host)["activeTeam"] == "red" else pages["bs"]
        ops = pages["ro"] if st(host)["activeTeam"] == "red" else pages["bo"]
        wait(spy, "window.ninocod.state.activeRole==='spy'")
        spy.wait_for_selector("#clue-word", state="visible")
        spy.fill("#clue-word", "TEST"); sr.sel(spy, "#clue-count", "2"); spy.click("#clue-btn")
        wait(ops, "window.ninocod.state.activeRole==='ops'")
        check("clue stored", (st(ops).get("clue") or {}).get("word") == "TEST", st(ops).get("clue"))

        # first tap selects, second tap reveals
        cards = ops.query_selector_all(".card")
        cards[0].click()
        time.sleep(.4)
        pending = ops.query_selector(".card.pending")
        check("first tap selects a card", pending is not None)
        check("confirm hint shown", ops.is_visible("#confirm-hint"))
        ops.screenshot(path=f"{SHOTS}/v4-confirm.png")
        cards[0].click()
        time.sleep(.8)
        rev = st(ops)["revealed"]
        check("second tap reveals", rev[0] is True, rev[:5])
        # ui-v2: the symbol face is two webp layers (frame + engraved symbol), not an SVG path
        has_sym = ops.evaluate("!!document.querySelector('.card.revealed .symwrap img.symframe') && !!document.querySelector('.card.revealed .symwrap img.symink')")
        loaded = ops.evaluate("(()=>{const i=document.querySelector('.card.revealed .symwrap img.symink'); return !!i && i.complete && i.naturalWidth>0})()")
        check("symbol card rendered", has_sym and loaded, f"layers={has_sym} loaded={loaded}")
        ops.screenshot(path=f"{SHOTS}/v4-symbol-card.png")

        # log with timestamps
        log_html = ops.inner_html("#log")
        check("log has timestamps", "<time>" in log_html)
        check("log copy button present", ops.is_visible("#copy-log"))

        # refresh a guest: must come back to the same seat
        before = [v for v in st(host)["players"].values() if v["name"] == "Badr"][0]
        pages["bo"].reload()
        wait(pages["bo"], "window.ninocod.state && window.ninocod.state.phase==='game'", timeout=10000)
        time.sleep(1.0)
        after = [v for v in st(pages["bo"])["players"].values() if v["name"] == "Badr"][0]
        check("guest keeps seat after refresh", after.get("team") == before.get("team") and after.get("role") == before.get("role"),
              f"{before} -> {after}")
        check("guest is back in the game view", pages["bo"].is_visible("#board"))
        pages["bo"].screenshot(path=f"{SHOTS}/v4-after-refresh.png")

        # host refresh keeps the match
        phase_before = st(host)["phase"]
        host.reload()
        wait(host, "window.ninocod.state && window.ninocod.state.phase==='game'", timeout=10000)
        check("host refresh restores the match", st(host)["phase"] == phase_before, st(host)["phase"])

        # timer expiry moves the turn on
        cur = st(host)
        team_before = cur["activeTeam"]; role_before = cur["activeRole"]
        host.evaluate("window.ninocod.state.deadline = Date.now()+800")
        time.sleep(3.0)
        cur2 = st(host)
        check("expired clock passes the turn", (cur2["activeTeam"], cur2["activeRole"]) != (team_before, role_before) or cur2["phase"] == "gameover",
              f"{team_before}/{role_before} -> {cur2['activeTeam']}/{cur2['activeRole']} phase={cur2['phase']}")
        check("timeout logged", "time up" in host.inner_text("#log").lower() or "انتهى وقت" in host.inner_text("#log"), host.inner_text("#log")[:120])

        # custom pack: 25 words accepted, fewer rejected
        host.click("#leave-btn") if False else None
        pg2 = ctx.new_page()
        pg2.goto(BASE)
        pg2.fill("#nick", "Packer")
        sr.sel(pg2, "#pack-select", "custom")
        check("custom box appears", pg2.is_visible("#custom-words"))
        pg2.fill("#custom-words", "alpha, beta, gamma")
        pg2.click("#create-btn")
        time.sleep(.6)
        err = pg2.evaluate("document.querySelector('#err').style.display!=='none' ? document.querySelector('#err').textContent : ''")
        check("short custom pack rejected", "25" in err, err)
        words = ",".join(f"w{i}" for i in range(30))
        pg2.fill("#custom-words", words)
        pg2.click("#create-btn")
        wait(pg2, "window.ninocod.state && window.ninocod.state.code")
        cw = st(pg2)["customWords"]
        check("custom pack stored", len(cw) == 30, len(cw))

        check("no console errors", len(errors) == 0, errors[:3])
        b.close()
finally:
    srv.terminate()

print("FAILS:", fails if fails else "none")
print("RESULT:", "V4 SMOKE PASSED" if not fails else "V4 SMOKE FAILED")
