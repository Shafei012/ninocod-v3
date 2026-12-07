import subprocess, sys, time, socket, os
from playwright.sync_api import sync_playwright
import shots_round as sr

PORT = 4842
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


srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--directory",
                        "/downloads/ninocod-v3/ui-v2"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
assert wait_port(PORT)
try:
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        ctx = b.new_context(viewport={"width": 1280, "height": 950})
        h = ctx.new_page(); h.goto(BASE); h.fill("#nick", "Rania")
        sr.sel(h, "#lang-select", "ar"); h.click("#create-btn")
        h.wait_for_function("window.ninocod.state.code")
        code = h.evaluate("window.ninocod.state.code")
        p2 = ctx.new_page(); p2.goto(BASE); p2.fill("#nick", "Omar"); p2.fill("#code-input", code); p2.click("#join-btn")
        p2.wait_for_function("window.ninocod.state")
        h.wait_for_function("Object.keys(window.ninocod.state.players).length===2")
        h.click("#seat-red-spy"); p2.click("#seat-red-ops"); time.sleep(.6)
        print("start visible:", h.is_visible("#start-btn"), "disabled:", h.get_attribute("#start-btn", "disabled"))
        h.click("#start-btn")
        time.sleep(.35)
        print("toast:", repr(h.inner_text("#err")), "visible:", h.is_visible("#err"))
        h.screenshot(path=OUT + "/17-start-toast.png")
        # spectator wording for a third player with no seat
        p3 = ctx.new_page(); p3.goto(BASE); p3.fill("#nick", "Hana"); p3.fill("#code-input", code); p3.click("#join-btn")
        p3.wait_for_function("window.ninocod.state"); time.sleep(.8)
        print("p3 lobby text has spectator word:", "مشاهد" in p3.inner_text("#lobby"))
        print("p3 players-list:", p3.inner_text("#players-list")[:160].replace("\n", " | "))
        p3.screenshot(path=OUT + "/18-spectator-lobby.png")
        b.close()
finally:
    srv.terminate()
