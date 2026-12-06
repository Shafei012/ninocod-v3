"""Word-face board shots: the exact 25 words from Mohamed's circled example (Telegram 65655054),
full board on desktop + mobile, plus 3x zooms of tiger / oasis / arrow, and a computed-style probe
of the word element (background / box-shadow) so any mask patch is proven, not guessed.
usage: python3 shot_wordboard.py <tag>"""
import subprocess, sys, time, socket, json
from playwright.sync_api import sync_playwright

PORT = 4878
BASE = f"http://localhost:{PORT}"
OUT = "/downloads/ninocod-v3/ui-v2/shots"
tag = sys.argv[1] if len(sys.argv) > 1 else "wb"

WORDS = ["blender","tiger","comet","pepper","cloud",
         "storm","cookie","castle","diamond","bottle",
         "kangaroo","night","oasis","subway","shovel",
         "river","flute","arrow","balloon","clover",
         "rabbit","celery","stadium","bucket","island"]
ZOOM = {"tiger":1, "oasis":12, "arrow":17}

SETW = """(words)=>{
  const cards=[...document.querySelectorAll('#board .card')];
  words.forEach((t,i)=>{
    const c=cards[i]; if(!c) return;
    if(typeof setFrontWord==='function'){ setFrontWord(c,t); return; }
    const w=c.querySelector('.face.front .word'), wt=c.querySelector('.face.front .word .wt');
    if(wt){ wt.textContent=t; w.setAttribute('dir',/[\\u0600-\\u06FF]/.test(t)?'rtl':'ltr');
            w.setAttribute('lang',/[\\u0600-\\u06FF]/.test(t)?'ar':'en'); }
  });
  const c=cards[0], w=c.querySelector('.face.front .word');
  const s=w?getComputedStyle(w):null;
  return {count:cards.length, setFrontWord:typeof setFrontWord,
          wordBg:s?s.backgroundColor:'', wordShadow:s?s.boxShadow:'',
          wordFont:s?s.fontFamily:'', wordPad:s?s.padding:''};
}"""

srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--directory", "/downloads/ninocod-v3/ui-v2"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
t0 = time.time()
while time.time() - t0 < 10:
    try:
        socket.create_connection(("127.0.0.1", PORT), .3).close(); break
    except OSError:
        time.sleep(.2)

def wait(pg, expr, t=9000):
    pg.wait_for_function("window.ninocod&&window.ninocod.state&&(" + expr + ")", timeout=t)

try:
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        for name, vp in (("desk", {"width": 1280, "height": 820}), ("mob", {"width": 390, "height": 844})):
            ctx = b.new_context(viewport=vp, device_scale_factor=2)
            host = ctx.new_page(); host.goto(BASE); time.sleep(.7)
            host.fill("#nick", "Rania"); host.click("#create-btn"); wait(host, "window.ninocod.state.code")
            code = host.evaluate("window.ninocod.state.code")
            host.click("#seat-red-spy"); time.sleep(.2)
            for nm, seat in (("Omar", "#seat-red-ops"), ("Salma", "#seat-blue-spy"), ("Badr", "#seat-blue-ops")):
                pg = ctx.new_page(); pg.goto(BASE); pg.fill("#nick", nm); pg.fill("#code-input", code); pg.click("#join-btn")
                wait(pg, "window.ninocod.state"); time.sleep(.3); pg.click(seat); time.sleep(.4)
            time.sleep(.5); host.click("#start-btn"); time.sleep(1.6)
            ops = ctx.pages[1]
            ops.bring_to_front(); time.sleep(.4)
            probe = ops.evaluate(SETW, WORDS)
            time.sleep(.8)
            print(name, "PROBE", json.dumps(probe))
            ops.locator("#board").screenshot(path=f"{OUT}/{tag}-board-{name}.png")
            for word, idx in ZOOM.items():
                ops.locator("#board .card").nth(idx).screenshot(path=f"{OUT}/{tag}-card-{word}-{name}.png")
            print(name, "saved", f"{tag}-board-{name}.png")
            ctx.close()
        b.close()
finally:
    srv.terminate()
