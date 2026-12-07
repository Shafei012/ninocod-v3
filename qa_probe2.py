import subprocess, sys, time, socket, os
from playwright.sync_api import sync_playwright
import shots_round as sr

PORT = 4844
BASE = "http://localhost:%d" % PORT
OUT = "/downloads/muse-etch/qa"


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
try:
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for label, vp, mobile in (("desktop", {"width": 1280, "height": 950}, False),
                                  ("mobile", {"width": 390, "height": 844}, True)):
            ctx = b.new_context(viewport=vp, device_scale_factor=2, is_mobile=mobile, has_touch=mobile)
            pages = []
            for nm in ["Rania", "Omar", "Salma", "Badr"]:
                pg = ctx.new_page(); pages.append(pg)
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
            time.sleep(.5)
            host.click("#start-btn")
            for pg in pages:
                wait(pg, "window.ninocod.state.phase==='game'")
            time.sleep(.6)
            team = st(host)["activeTeam"]
            spy = pages[0] if team == "red" else pages[2]
            ops = pages[1] if team == "red" else pages[3]
            spy.wait_for_selector("#clue-word", state="visible", timeout=8000)
            spy.fill("#clue-word", "P1"); sr.sel(spy, "#clue-count", "2"); spy.click("#clue-btn")
            wait(host, "window.ninocod.state.activeRole==='ops'")
            time.sleep(.8)
            s = st(host)
            btn = ops.evaluate("""(()=>{const e=document.querySelector('#end-guess-btn');
                return {display:getComputedStyle(e).display, text:e.textContent.trim()};})()""")
            print(label, "canEndGuessing=", s.get("canEndGuessing"), "guessesLeft=", s.get("guessesLeft"),
                  "button=", btn, "opsTurn=", s["activeRole"])
            ops.screenshot(path=OUT + "/22-%s-after-clue.png" % label)
            ctx.close()
        b.close()
finally:
    srv.terminate()
