import subprocess, sys, time, socket
from playwright.sync_api import sync_playwright

PORT = 4862
BASE = "http://localhost:%d/?net=p2p" % PORT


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
        c1 = b.new_context(viewport={"width": 1280, "height": 950})
        h = c1.new_page(); h.goto(BASE); h.fill("#nick", "Rania"); h.click("#create-btn")
        h.wait_for_function("window.ninocod.state && window.ninocod.state.code")
        code = h.evaluate("window.ninocod.state.code")
        c2 = b.new_context(viewport={"width": 1280, "height": 950})
        g = c2.new_page(); g.goto(BASE); g.fill("#nick", "Omar"); g.fill("#code-input", code); g.click("#join-btn")
        h.wait_for_function("Object.keys(window.ninocod.state.players).length===2", timeout=25000)
        time.sleep(1.0)
        print("guest playerId:", g.evaluate("window.ninocod.playerId"))
        print("guest players keys:", list(g.evaluate("Object.keys(window.ninocod.state.players)")))
        g.click("#seat-red-ops"); time.sleep(1.5)
        info = g.evaluate("""(()=>{const b=document.querySelector('#ready-btn');
            const me=window.ninocod.state.players[window.ninocod.playerId];
            return {display:b.style.display, computed:getComputedStyle(b).display, netMode:window.ninocod.netMode,
                    isHost:window.ninocod.isHost, me:me, phase:window.ninocod.state.phase};})()""")
        print("guest ready-btn:", info)
        print("host sees:", h.evaluate("Object.values(window.ninocod.state.players)"))
        b.close()
finally:
    srv.terminate()
