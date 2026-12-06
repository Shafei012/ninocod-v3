import time, sys
sys.path.insert(0,'/downloads/ninocod-v3')
from test_scenarios import start_server, room, S, wait_state, BASE
from playwright.sync_api import sync_playwright
srv=start_server()
try:
    with sync_playwright() as pw:
        ctx=pw.chromium.launch().new_context(viewport={"width":1280,"height":900})
        errors=[]
        pages, code = room(ctx,"en",errors)
        print("room",code,"players",len(S(pages["rs"])["players"]))
        pages["rs"].close()
        time.sleep(0.6)
        sp5=ctx.new_page(); sp5.on("pageerror",lambda e: errors.append(str(e)))
        sp5.goto(BASE); sp5.fill("#nick","Mona"); sp5.fill("#code-input",code); sp5.click("#join-btn")
        for t in range(12):
            time.sleep(1)
            st=S(sp5)
            alive={k:(S(p) is not None) for k,p in pages.items() if k!="rs"}
            hosts={k:p.evaluate("window.ninocod.isHost") for k,p in pages.items() if k!="rs"}
            hosts["sp5"]=sp5.evaluate("window.ninocod.isHost")
            print(t+1,"s sp5state:", (st and st["phase"], len(st["players"]) if st else None),
                  "alive:",alive,"hosts:",hosts,"errs:",errors[:3])
            if st and len(st["players"])>=5: print("MIGRATED OK"); break
        ctx.close()
finally:
    srv.terminate()
