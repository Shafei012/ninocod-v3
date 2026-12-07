import subprocess, sys, time, socket, os
from playwright.sync_api import sync_playwright
import shots_round as sr

PORT = 4843
BASE = "http://localhost:%d" % PORT
OUT = "/downloads/muse-etch/qa"
os.makedirs(OUT, exist_ok=True)


def wait_port(p, t=10):
    t0 = time.time()
    while time.time() - t0 < t:
        try:
            socket.create_connection(("127.0.0.1", p), .3).close(); return True
        except OSError:
            time.sleep(.2)


def st(pg):
    return pg.evaluate("window.ninocod && window.ninocod.state")


def wait(pg, expr, t=10000):
    pg.wait_for_function("window.ninocod && window.ninocod.state && (" + expr + ")", timeout=t)


srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--directory",
                        "/downloads/ninocod-v3/ui-v2"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
assert wait_port(PORT)
res = []
try:
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        ctx = b.new_context(viewport={"width": 1280, "height": 950})
        errs, bad = [], []
        pages = []
        for nm in ["Rania", "Omar", "Salma", "Badr"]:
            pg = ctx.new_page()
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.on("response", lambda r: bad.append("%d %s" % (r.status, r.url.split("/")[-1])) if r.status >= 400 else None)
            pages.append(pg)
        host = pages[0]
        host.goto(BASE); host.fill("#nick", "Rania"); sr.sel(host, "#lang-select", "ar")
        host.click("#create-btn"); wait(host, "window.ninocod.state.code")
        code = host.evaluate("window.ninocod.state.code")
        for pg, nm in zip(pages[1:], ["Omar", "Salma", "Badr"]):
            pg.goto(BASE); pg.fill("#nick", nm); pg.fill("#code-input", code); pg.click("#join-btn")
            wait(pg, "window.ninocod.state")
        for pg in pages:
            wait(pg, "Object.keys(window.ninocod.state.players).length===4")
        for pi, seat in [(0, "red-spy"), (1, "red-ops"), (2, "blue-spy"), (3, "blue-ops")]:
            pages[pi].click("#seat-" + seat)
        time.sleep(.6)
        # short timer to test the clock: 1:00 spy / 0:30 ops
        sr.sel(host, "#timer-select", "60/30")
        wait(host, "window.ninocod.state.timer && window.ninocod.state.timer.on===true")
        host.click("#start-btn")
        for pg in pages:
            wait(pg, "window.ninocod.state.phase==='game'")
        time.sleep(.6)
        spyof = {"red": pages[0], "blue": pages[2]}
        opsof = {"red": pages[1], "blue": pages[3]}
        team = st(host)["activeTeam"]
        # --- end-guessing straight after a clue, before any guess
        s = spyof[team]
        s.wait_for_selector("#clue-word", state="visible", timeout=8000)
        s.fill("#clue-word", "E1"); sr.sel(s, "#clue-count", "3"); s.click("#clue-btn")
        wait(host, "window.ninocod.state.activeRole==='ops'")
        time.sleep(.4)
        ops = opsof[team]
        print("end-guess button visible:", ops.is_visible("#end-guess-btn"))
        if ops.is_visible("#end-guess-btn"):
            ops.click("#end-guess-btn"); time.sleep(1.0)
            t2 = st(host)["activeTeam"]
            res.append(("end guessing passes the turn", t2 != team, "%s -> %s" % (team, t2)))
        # --- wrong guess on a neutral card switches the turn
        team = st(host)["activeTeam"]
        ops = opsof[team]
        nidx = st(host)["colors"].index("neutral")
        c = ops.query_selector_all("#board .card")[nidx]
        c.click(); time.sleep(.25); c.click()
        time.sleep(1.2)
        t3 = st(host)["activeTeam"]
        res.append(("neutral hit ends the turn", t3 != team, "%s -> %s" % (team, t3)))
        # --- let the clock run out on the spymaster
        team = st(host)["activeTeam"]
        spy = spyof[team]
        spy.wait_for_selector("#clue-word", state="visible", timeout=8000)
        before = st(host)["activeRole"]
        spy.screenshot(path=OUT + "/19-clock-spy.png")
        t0 = time.time()
        switched = False
        while time.time() - t0 < 75:
            s2 = st(host)
            if s2["activeTeam"] != team or s2["activeRole"] != before:
                switched = True; break
            time.sleep(2)
        res.append(("spymaster clock expiry passes the turn", switched,
                    "waited %.0fs, role=%s team=%s" % (time.time() - t0, st(host)["activeRole"], st(host)["activeTeam"])))
        spy.screenshot(path=OUT + "/20-clock-after.png")
        # --- a player leaves mid-game
        team = st(host)["activeTeam"]
        leaving = opsof[team]
        before_n = len(st(host)["players"])
        leaving.click("#leave-btn"); time.sleep(1.5)
        after_n = len(st(host)["players"])
        res.append(("leaving mid-game removes the player", after_n == before_n - 1, "%d -> %d" % (before_n, after_n)))
        res.append(("leaving mid-game keeps the board playable", st(host)["phase"] == "game", st(host)["phase"]))
        host.screenshot(path=OUT + "/21-after-leave.png")
        # --- host tab closes: does another tab take over?
        host.close(); time.sleep(4.0)
        alive = pages[2]
        try:
            phase = st(alive)["phase"]
        except Exception as e:
            phase = "state lost: %s" % e
        res.append(("host close: another tab keeps the state", phase == "game", phase))
        res.append(("no console errors during the flow", not errs, errs[:3]))
        res.append(("no 4xx during the flow", not bad, bad[:3]))
        b.close()
finally:
    srv.terminate()

for name, ok, det in res:
    print(("PASS " if ok else "FAIL ") + name + " :: " + str(det))
