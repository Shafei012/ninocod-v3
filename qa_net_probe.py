import subprocess, sys, time, socket
from playwright.sync_api import sync_playwright

PORT = 4851
BASE = "http://localhost:%d" % PORT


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
        h = ctx.new_page()
        errs = []
        h.on("console", lambda m: errs.append(m.type + ": " + m.text))
        h.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
        h.on("response", lambda r: errs.append("HTTP %d %s" % (r.status, r.url.split("/")[-1])) if r.status >= 400 else None)
        h.goto(BASE)
        print("Net:", h.evaluate("typeof window.Net"), "Peer:", h.evaluate("typeof window.Peer"))
        h.fill("#nick", "Rania")
        h.click("#create-btn")
        time.sleep(1.2)
        print("state:", h.evaluate("!!(window.ninocod && window.ninocod.state)"))
        print("chan mode:", h.evaluate("window.Net && window.Net.mode ? window.Net.mode() : 'n/a'"))
        for e in errs[:12]:
            print("  ", e)
        b.close()
finally:
    srv.terminate()
