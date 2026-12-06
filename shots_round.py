import os
import subprocess, sys, time, os, socket
from playwright.sync_api import sync_playwright


def sel(page, selector, value):
    """ui-v2 hides the real <select>s behind chips, so set the value and fire change like the chips do."""
    page.eval_on_selector(selector, "(e,v)=>{e.value=v;e.dispatchEvent(new Event('change',{bubbles:true}))}", str(value))

PORT = 4823
BASE = f"http://localhost:{PORT}"
SHOTS = "/downloads/ninocod-v3/shots"
PREFIX = sys.argv[1] if len(sys.argv) > 1 else "round"
os.makedirs(SHOTS, exist_ok=True)

def wait_port(port, timeout=10):
    t0=time.time()
    while time.time()-t0<timeout:
        try:
            socket.create_connection(("127.0.0.1",port),.3).close(); return True
        except OSError: time.sleep(.2)
    return False

def start_server():
    p = subprocess.Popen([sys.executable,"-m","http.server",str(PORT),"--directory","/downloads/ninocod-v3/ui-v2"],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    assert wait_port(PORT), "server did not start"
    return p

def wait_state(page, js, timeout=8000):
    page.wait_for_function(f"window.ninocod && window.ninocod.state && ({js})", timeout=timeout)

def build_game(ctx, errors):
    pages = {k: ctx.new_page() for k in ["rs","ro","bs","bo"]}
    for k,p in pages.items():
        p.on("console", lambda m: errors.append(m.text) if m.type=="error" else None)
        p.on("pageerror", lambda e: errors.append(str(e)))
    host = pages["rs"]
    host.goto(BASE); sel(host, "#lang-select", os.environ.get("NINOCOD_LANG","en")); host.fill("#nick","Rania"); host.click("#create-btn")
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
    return pages, code

def snap(ctx, pages, tag, errors):
    pages["rs"].screenshot(path=f"{SHOTS}/{PREFIX}-{tag}-lobby.png")
    pages["rs"].click("#start-btn")
    for p in pages.values(): wait_state(p, "window.ninocod.state.phase==='game'")
    first = pages["rs"].evaluate("window.ninocod.state.activeTeam")
    spy = pages["rs" if first=="red" else "bs"]
    ops = pages["ro" if first=="red" else "bo"]
    spy.screenshot(path=f"{SHOTS}/{PREFIX}-{tag}-spyboard.png")
    ops.screenshot(path=f"{SHOTS}/{PREFIX}-{tag}-opsboard.png")
    # play one clue + one correct guess so a revealed card shows
    spy.wait_for_selector("#clue-word", state="visible", timeout=5000)
    spy.fill("#clue-word", "test"); sel(spy, "#clue-count", "1"); spy.click("#clue-btn")
    wait_state(ops, "window.ninocod.state.activeRole==='ops'")
    own = ops.evaluate("""() => {
      const s = window.ninocod.state;
      return s.colors.findIndex((c,i)=>c===s.activeTeam && !s.revealed[i]);
    }""")
    ops.click(f".card[data-index='{own}']")
    time.sleep(0.9)
    ops.screenshot(path=f"{SHOTS}/{PREFIX}-{tag}-revealed.png")
    ops.click("#end-guess-btn")

def main():
    srv = start_server()
    errors = []
    try:
        with sync_playwright() as pw:
            d = pw.chromium.launch().new_context(viewport={"width":1280,"height":900})
            home = d.new_page(); home.goto(BASE); home.fill("#nick","x")
            home.screenshot(path=f"{SHOTS}/{PREFIX}-desktop-home.png"); home.close()
            pages, code = build_game(d, errors)
            snap(d, pages, "desktop", errors)
            d.close()
            m = pw.chromium.launch().new_context(viewport={"width":390,"height":844}, is_mobile=True, has_touch=True)
            home = m.new_page(); home.goto(BASE)
            home.screenshot(path=f"{SHOTS}/{PREFIX}-mobile-home.png"); home.close()
            pages, code = build_game(m, errors)
            snap(m, pages, "mobile", errors)
            m.close()
    finally:
        srv.terminate()
    real = [e for e in errors if "favicon" not in e]
    if real:
        print("CONSOLE ERRORS:"); [print(" -", e) for e in real[:10]]
    print("SHOTS DONE", PREFIX)

if __name__ == "__main__":
    main()
