"""Deterministic capture of the full reveal sequence in p2p mode.

glow beat (word card + gold glow) -> confirm -> the real CSS animation stepped frame by frame
(.card.pop .card-inner -> card-reveal 1000ms) so the flip, lift, hang and settle are captured at a
known 10ms spacing instead of whatever a screenshot burst happens to land on.

Frames land in /downloads/rev/seq/. Run from /downloads/ninocod-v3.
"""
import subprocess, sys, time, socket, os, glob
from playwright.sync_api import sync_playwright
import shots_round as sr

PORT = 4897
BASE = "https://shafei012.github.io/ninocod-v3/ui-v2/?net=p2p"
OUT = "/downloads/rev/k2_live_tmp"
STEP = 20
DUR = 1000


def wait_port(p, t=10):
    t0 = time.time()
    while time.time() - t0 < t:
        try:
            socket.create_connection(("127.0.0.1", p), .3).close(); return True
        except OSError:
            time.sleep(.2)


def st(pg):
    return pg.evaluate("window.ninocod && window.ninocod.state")


def wait(pg, e, timeout=25000):
    pg.wait_for_function("window.ninocod && window.ninocod.state && (" + e + ")", timeout=timeout)


os.makedirs(OUT, exist_ok=True)
for f in glob.glob(OUT + "/*.png"):
    os.remove(f)

try:
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=True, args=["--disable-dev-shm-usage","--disable-gpu"])
        c1 = b.new_context(viewport={"width": 1280, "height": 950}, device_scale_factor=4)
        host = c1.new_page()
        host.goto(BASE)
        host.fill("#nick", "Rania")
        sr.sel(host, "#lang-select", "ar")
        host.click("#create-btn")
        wait(host, "window.ninocod.state.code")
        code = host.evaluate("window.ninocod.state.code")
        others = {}
        for nm in ["Omar", "Salma", "Badr"]:
            c = b.new_context(viewport={"width": 1280, "height": 950}, device_scale_factor=4)
            pg = c.new_page()
            pg.goto(BASE)
            pg.fill("#nick", nm)
            pg.fill("#code-input", code)
            pg.click("#join-btn")
            others[nm] = (c, pg)
        wait(host, "Object.keys(window.ninocod.state.players).length===4")
        ops = others["Omar"][1]
        errs=[]; ops.__errs=errs
        ops.on('pageerror', lambda e: errs.append('PAGEERROR: '+str(e)))
        ops.on('console', lambda m: errs.append('CONSOLE '+m.type+': '+m.text) if m.type in ('error','warning') else None)
        host.click("#seat-red-spy")
        ops.click("#seat-red-ops")
        others["Salma"][1].click("#seat-blue-spy")
        others["Badr"][1].click("#seat-blue-ops")
        wait(host, "Object.values(window.ninocod.state.players).filter(x=>x.team&&x.role).length===4")
        for nm in ["Omar", "Salma", "Badr"]:
            others[nm][1].click("#ready-btn")
        time.sleep(1.2)
        host.click("#start-btn")
        for pg in (host, ops):
            wait(pg, "window.ninocod.state.phase==='game'")
        time.sleep(1.0)
        time.sleep(1.8)
        time.sleep(1.0)
        ops.set_viewport_size({"width":1400,"height":1200})
        time.sleep(0.6)
        ops.add_style_tag(content="*{animation:none!important;transition:none!important} html,body{background:#151922!important}")
        ops.add_style_tag(content="*{opacity:1!important;filter:none!important} .card-inner,.card .face{transform:none!important;backface-visibility:visible!important}")
        time.sleep(1.2)
        targets = [("BAKER", None), ("SAXOPHONE", None), ("TORCH", None), ("أسطرلاب", "ar")]
        for n, (w, mode) in enumerate(targets):
            ops.evaluate("""([i, word, mode]) => {
              const c = document.querySelectorAll('#board .card')[i];
              const el = c.querySelector('.word');
              const wt = el.querySelector('.wt');
              /* set the text INSIDE .wt: replacing .word's textContent deletes .wt and then fitWord()
                 returns early, so the card kept a default font-size (fake 6.2% ink measurement). */
              if (wt && wt.firstChild) { wt.firstChild.nodeValue = word; wt.__node = wt.firstChild; wt.__txt = word; }
              else el.textContent = word;
              el.style.visibility = 'visible';
              if (mode === 'ar') { el.setAttribute('dir','rtl'); el.setAttribute('lang','ar'); }
              else { el.setAttribute('dir','ltr'); el.setAttribute('lang','en'); }
              window.dispatchEvent(new Event('resize'));
            }""", [n, w, mode])
        print('PAGEERRORS', getattr(ops,'__errs',None))
        ops.screenshot(path='/downloads/rev/k2_fullpage_diag.png', full_page=False)
        print('DIAG saved')
        print('DOCBG', ops.evaluate("()=>[getComputedStyle(document.documentElement).backgroundColor, getComputedStyle(document.body).backgroundColor, window.scrollX, window.scrollY, innerWidth, innerHeight]"))
        print('OPACITY', ops.evaluate("()=>{const c=document.querySelectorAll('#board .card')[0]; const f=c.querySelector('.face.front'); const g=x=>x?getComputedStyle(x).opacity+'/'+getComputedStyle(x).visibility+'/'+getComputedStyle(x).display:'none'; return [g(c), g(c.querySelector('.card-inner')), g(f)];}"))
        print('FACE', ops.evaluate("()=>{const c=document.querySelectorAll('#board .card')[0]; const f=c.querySelector('.face.front'); const svg=c.querySelector('svg.wordframe'); const w=c.querySelector('.word'); const d=e=>e?[e.tagName, Math.round(e.getBoundingClientRect().width), Math.round(e.getBoundingClientRect().height), getComputedStyle(e).display, getComputedStyle(e).visibility, getComputedStyle(e).opacity, getComputedStyle(e).clipPath]:null; return {card:d(c), inner:d(c.querySelector('.card-inner')), face:d(f), svg:d(svg), word:d(w), wt:d(c.querySelector('.wt')), nfaces:c.querySelectorAll('.face').length, html:(f?f.innerHTML:'').slice(0,160)};}"))
        print('AT-CARD', ops.evaluate("()=>{const c=document.querySelectorAll('#board .card')[0]; const r=c.getBoundingClientRect(); const e=document.elementFromPoint(r.x+r.width/2, r.y+r.height/2); return e? (e.tagName+'.'+e.className+' bg='+getComputedStyle(e).backgroundColor+' z='+getComputedStyle(e).zIndex):null;}"))
        print('COVER', ops.evaluate("()=>{const out=[]; document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect(); if(r.width>=innerWidth*0.98&&r.height>=innerHeight*0.98){const cs=getComputedStyle(e); if(cs.display!=='none'&&cs.visibility!=='hidden') out.push(e.tagName+'.'+(e.id||'')+'.'+String(e.className).slice(0,40)+' bg='+cs.backgroundColor+' op='+cs.opacity+' z='+cs.zIndex);}}); return out.slice(0,12);}"))
        for n2 in range(4):
            ops.evaluate("(i)=>{const cs=[...document.querySelectorAll('#board .card')]; cs.forEach((c,j)=>{c.style.visibility=(j===i?'visible':'hidden')}); cs[i].scrollIntoView({block:'center'})}", n2)
            time.sleep(0.9)
            print('probe', n2, ops.evaluate("(i)=>{const c=document.querySelectorAll('#board .card')[i];const el=c.querySelector('.word');const wt=el.querySelector('.wt');return [c.clientWidth, getComputedStyle(el).fontSize, wt?getComputedStyle(wt).fontSize:null, el.style.transform];}", n2))
            bb = ops.evaluate("(i)=>{const c=document.querySelectorAll('#board .card')[i]; const r=c.getBoundingClientRect(); return [r.x+window.scrollX,r.y+window.scrollY,r.width,r.height];}", n2)
            ops.locator('#board .card').nth(n2).screenshot(path='/downloads/rev/K2_word_%d.png'%n2, animations='disabled')
            print('card', n2, 'css', [round(v) for v in bb])
        print('CARD SHOTS OK')
        b.close()
        raise SystemExit(0)
        rects = ops.evaluate("""() => { const b=document.querySelector('#board').getBoundingClientRect();
          return [...document.querySelectorAll('#board .card')].slice(0,4).map(c=>{const r=c.getBoundingClientRect();
          return [r.x-b.x, r.y-b.y, r.width, r.height];}); }""")
        import json
        open('/tmp/card_rects.json','w').write(json.dumps(rects))
        ops.query_selector('#board').screenshot(path='/downloads/rev/K2_board_hi.png', timeout=20000, animations='disabled')
        print("BOARD HI OK", rects[0])
        b.close()
        raise SystemExit(0)
except Exception as e:
    print('ERR', type(e).__name__, e)
