"""One run: builds the four SYM-1 symbol cards from his own symbol files, the word cards, the spy card and a blank card."""
import time, base64, json
from playwright.sync_api import sync_playwright
BASE="http://127.0.0.1:8130/?net=p2p"
def wait(pg,e,t=25000): pg.wait_for_function("window.ninocod && window.ninocod.state && ("+e+")", timeout=t)
with sync_playwright() as pw:
    b=pw.chromium.launch(headless=True)
    c1=b.new_context(viewport={"width":1440,"height":1100}); host=c1.new_page(); host.goto(BASE)
    host.fill("#nick","Rania"); host.click("#create-btn"); wait(host,"window.ninocod.state.code")
    code=host.evaluate("window.ninocod.state.code"); others={}
    for nm in ["Omar","Salma","Badr"]:
        c=b.new_context(viewport={"width":1440,"height":1100}); pg=c.new_page(); pg.goto(BASE)
        pg.fill("#nick",nm); pg.fill("#code-input",code); pg.click("#join-btn"); others[nm]=(c,pg)
    wait(host,"Object.keys(window.ninocod.state.players).length===4")
    ops=others["Omar"][1]
    host.click("#seat-red-spy"); ops.click("#seat-red-ops")
    others["Salma"][1].click("#seat-blue-spy"); others["Badr"][1].click("#seat-blue-ops")
    wait(host,"Object.values(window.ninocod.state.players).filter(x=>x.team&&x.role).length===4")
    for nm in ["Omar","Salma","Badr"]: others[nm][1].click("#ready-btn")
    time.sleep(1.2); host.click("#start-btn")
    for pg in (host,ops): wait(pg,"window.ninocod.state.phase==='game'")
    time.sleep(3.0)
    def shot(pg,name):
        cli=pg.context.new_cdp_session(pg)
        r=cli.send("Page.captureScreenshot",{"format":"png","fromSurface":False})
        open("/downloads/rev/%s.png"%name,"wb").write(base64.b64decode(r["data"]))
    # spy board: word on red
    shot(host,"G_spy")
    open("/downloads/rev/G_spy.json","w").write(json.dumps(host.evaluate("()=>[...document.querySelectorAll('#board .card')].map(c=>{const r=c.getBoundingClientRect();return [r.x+window.scrollX,r.y+window.scrollY,r.width,r.height,c.dataset.color];})")))
    # operative: two words + a blank card
    for n,w in ((0,"BAKER"),(1,"أسطرلاب")):
        ops.evaluate("""([i,word])=>{const c=document.querySelectorAll('#board .card')[i];
          const el=c.querySelector('.word'), wt=el.querySelector('.wt');
          if(wt&&wt.firstChild){wt.firstChild.nodeValue=word; wt.__node=wt.firstChild; wt.__txt=word;} else el.textContent=word;
          const ar=/[\\u0600-\\u06FF]/.test(word);
          el.setAttribute('dir',ar?'rtl':'ltr'); el.setAttribute('lang',ar?'ar':'en');
          window.dispatchEvent(new Event('resize'));}""",[n,w])
    time.sleep(0.8)
    # blank card = the same word card with no word and no rules
    # blank card: no word at all, and the rules are removed AFTER the last fit, because fitWord re-creates them
    ops.evaluate("""()=>{const c=document.querySelectorAll('#board .card')[2];
      const el=c.querySelector('.word'), wt=el.querySelector('.wt');
      if(wt&&wt.firstChild){wt.firstChild.nodeValue=' '; wt.__node=wt.firstChild; wt.__txt=' ';}
      window.dispatchEvent(new Event('resize'));}""")
    time.sleep(1.2)
    ops.evaluate("""()=>{const c=document.querySelectorAll('#board .card')[2];
      c.querySelectorAll('.wrule,.wdot').forEach(n=>n.remove());
      const el=c.querySelector('.word'); if(el) el.style.display='none';}""")
    time.sleep(0.5)
    shot(ops,"G_ops")
    # ZOOMSHOT: one card scaled 3x in the page so the ink can be measured finer than one board pixel
    for i in (0,1):
        ops.evaluate("(i)=>{const c=document.querySelectorAll('#board .card')[i]; c.style.transformOrigin='top left'; c.style.transform='scale(3)'; c.scrollIntoView({block:'center'});}", i)
        time.sleep(0.8)
        shot(ops,"G_zoom_%d"%i)
        open("/downloads/rev/G_zoom_%d.json"%i,"w").write(json.dumps(ops.evaluate("(i)=>{const c=document.querySelectorAll('#board .card')[i]; const r=c.getBoundingClientRect(); return [r.x+window.scrollX,r.y+window.scrollY,r.width,r.height];}", i)))
        ops.evaluate("(i)=>{document.querySelectorAll('#board .card')[i].style.transform='';}", i)
        time.sleep(0.3)
    # four symbol cards built from the app's own symbol face, with his own symbol files
    rect=host.evaluate("""()=>{
      const wrap=document.createElement('div');
      wrap.style.cssText='position:fixed;left:40px;top:40px;display:flex;gap:18px;z-index:99999;background:#151922;padding:18px';
      document.body.appendChild(wrap);
      const want=[['red','watch'],['blue','key'],['assassin','raven'],['neutral','hourglass']];
      want.forEach(([col,nm],i)=>{
        const d=document.createElement('div');
        d.className='card'; d.dataset.color=col;
        d.style.cssText='position:relative;width:170px;height:109px;flex:0 0 auto';
        d.innerHTML=window.ninocod.symbolFace(col,null,i);
        const img=d.querySelector('.symink');
        if(img) img.src='themes/engraver/symbols/'+nm+'.webp';
        wrap.appendChild(d);
      });
      const r=wrap.getBoundingClientRect(); return [r.x,r.y,r.width,r.height];
    }""")
    time.sleep(1.6)
    shot(host,"G_sym")
    open("/downloads/rev/G_sym.json","w").write(json.dumps(rect))
    print("GRID CAPTURES OK", [round(v) for v in rect])
    b.close()
