import shots_round as sr
import subprocess, sys, time, os, socket
from playwright.sync_api import sync_playwright

BASE = "http://localhost:4824"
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

srv = subprocess.Popen([sys.executable, "-m", "http.server", "4824", "--directory", "/downloads/ninocod-v3/ui-v2"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
assert wait_port(4824)

def st(pg):
    return pg.evaluate("window.ninocod && window.ninocod.state")

def wait(pg, expr, timeout=8000):
    pg.wait_for_function("window.ninocod && window.ninocod.state && (" + expr + ")", timeout=timeout)

def make_room(ctx, lang="en", timer="300/120"):
    errors = []
    pages = {k: ctx.new_page() for k in ["rs", "ro", "bs", "bo"]}
    for pg in pages.values():
        pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errors.append(str(e)))
    host = pages["rs"]
    host.add_init_script("window.__sfx=[];const _p=HTMLMediaElement.prototype.play;"
                         "HTMLMediaElement.prototype.play=function(){try{window.__sfx.push(this.src)}catch(e){};return _p.apply(this,arguments)};")
    host.goto(BASE); host.fill("#nick", "Rania")
    sr.sel(host, "#lang-select", lang)
    host.click("#create-btn")
    wait(host, "window.ninocod.state.code")
    code = host.evaluate("window.ninocod.state.code")
    names = {"ro": "Omar", "bs": "Salma", "bo": "Badr"}
    for k, nm in names.items():
        pg = pages[k]; pg.goto(BASE); pg.fill("#nick", nm); pg.fill("#code-input", code); pg.click("#join-btn")
        wait(pg, "window.ninocod.state")
    for pg in pages.values():
        wait(pg, "Object.keys(window.ninocod.state.players).length===4")
    pages["rs"].click("#seat-red-spy"); pages["ro"].click("#seat-red-ops")
    pages["bs"].click("#seat-blue-spy"); pages["bo"].click("#seat-blue-ops")
    for pg in pages.values():
        wait(pg, "Object.values(window.ninocod.state.players).filter(x=>x.team&&x.role).length===4")
    if timer:
        sr.sel(host, "#timer-select", timer)
        wait(host, "window.ninocod.state.timer && window.ninocod.state.timer.on===true")
    host.click("#start-btn")
    for pg in pages.values():
        wait(pg, "window.ninocod.state.phase==='game'")
    return pages, host, code, errors

def play_round(pages, host, max_steps=90, tag="en"):
    steps = 0
    shots = 0
    while steps < max_steps:
        s = st(host)
        if s["phase"] != "game":
            break
        team = s["activeTeam"]
        spy = pages["rs"] if team == "red" else pages["bs"]
        ops = pages["ro"] if team == "red" else pages["bo"]
        if s["activeRole"] == "spy":
            wait(spy, "window.ninocod.state.activeRole==='spy'", 8000)
            spy.wait_for_selector("#clue-word", state="visible", timeout=8000)
            spy.fill("#clue-word", f"C{steps}")
            sr.sel(spy, "#clue-count", "2")
            spy.click("#clue-btn")
            wait(host, "window.ninocod.state.activeRole==='ops'", 8000)
        else:
            wait(ops, "window.ninocod.state.activeRole==='ops'", 8000)
            s = st(host)
            idx = next((i for i in range(25) if s["colors"][i] == team and not s["revealed"][i]), None)
            if idx is None:
                break
            cards = ops.query_selector_all(".card")
            cards[idx].click(); time.sleep(.25); cards[idx].click()
            wait(host, f"window.ninocod.state.revealed[{idx}]===true", 8000)
            time.sleep(.3)
            if shots < 2 and sum(st(host)["revealed"]) > 3:
                ops.screenshot(path=f"{SHOTS}/v4-{tag}-midgame.png"); shots += 1
        steps += 1
    return steps

try:
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)

        # ---- English full round to a win
        ctx = b.new_context(viewport={"width": 1280, "height": 950})
        pages, host, code, errors = make_room(ctx, "en", "300/120")
        print("room", code)
        steps = play_round(pages, host, tag="en")
        s = st(host)
        check("round reached gameover", s["phase"] == "gameover", f"steps={steps} phase={s['phase']}")
        check("a winner is set", s.get("winner") in ("red", "blue"), s.get("winner"))
        check("all cards of winner team revealed",
              all(not (s["colors"][i] == s["winner"] and not s["revealed"][i]) for i in range(25)))
        winner_page = pages["rs"] if s["winner"] == "red" else pages["bs"]
        check("winner overlay visible", winner_page.is_visible("#winner-overlay .winner-card") or winner_page.is_visible("#winner-overlay"))
        winner_page.screenshot(path=f"{SHOTS}/v4-en-winner.png")
        log_txt = winner_page.inner_text("#log")
        check("log records the round", (log_txt.count("clue") + log_txt.count("تلميح")) >= 3, log_txt[:200].replace("\n", " | "))
        sym_count = winner_page.evaluate("document.querySelectorAll('.card.revealed .symwrap').length")
        check("revealed cards keep one symbol card each", sym_count == sum(s["revealed"]), f"{sym_count} vs {sum(s['revealed'])}")
        endw = winner_page.evaluate("document.querySelectorAll('.card.endword').length")
        check("unpicked cards stay word face at game end (endword)", endw == 25 - sum(s["revealed"]), f"{endw} vs {25-sum(s['revealed'])}")
        played = host.evaluate("(window.__sfx||[]).filter(s=>s.indexOf('win-')>=0)")
        want = "win-" + s["winner"]
        check("winner voice names the winning side",
              bool(played) and played[-1].split("/")[-1].replace(".mp3", "") == want,
              f"{played[-1:]} vs {want}")
        shown = winner_page.inner_text("#winner-title")
        team_label = winner_page.inner_text("#title-red" if s["winner"] == "red" else "#title-blue")
        check("overlay names the same team as the voice", team_label in shown, f"{shown!r} vs {team_label!r}")
        check("no console errors (en)", len(errors) == 0, errors[:3])

        # mobile view of the finished board (same profile: our sync is per-browser)
        mob = pages["bo"]
        mob.set_viewport_size({"width": 390, "height": 844})
        time.sleep(1.2)
        mob.screenshot(path=f"{SHOTS}/v4-mobile-board.png", full_page=True)
        check("mobile page renders the board", mob.evaluate("!!document.querySelector('.board')"))
        mob.set_viewport_size({"width": 1280, "height": 950})

        # ---- Arabic room, RTL check
        ctx2 = b.new_context(viewport={"width": 1280, "height": 950})
        pages2, host2, code2, errors2 = make_room(ctx2, "ar", "120/60")
        print("room ar", code2)
        steps2 = play_round(pages2, host2, max_steps=8, tag="ar")
        pages2["rs"].screenshot(path=f"{SHOTS}/v4-ar-spymaster.png")
        check("arabic board is RTL", pages2["rs"].evaluate("document.documentElement.dir") == "rtl")
        check("arabic ui strings", "الأحمر" in pages2["rs"].inner_text("body") or "المتبقي" in pages2["rs"].inner_text("body"))
        check("arabic timer label", "الوقت" in pages2["rs"].inner_text("#timer-select") or pages2["rs"].is_visible("#timer-pill"))
        check("no console errors (ar)", len(errors2) == 0, errors2[:3])

        b.close()
finally:
    srv.terminate()

print("FAILS:", fails if fails else "none")
print("RESULT:", "FULL ROUND PASSED" if not fails else "FULL ROUND FAILED")
