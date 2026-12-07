"""QA sweep across game modes: player counts 2/3/4/6/8, both word packs, hidden and revealed cards,
the assassin card, alternating teams, and a phone-sized viewport. Reports, does not fix."""
import subprocess, sys, time, socket, json, os, re
from playwright.sync_api import sync_playwright
import shots_round as sr

PORT = 4841
BASE = "http://localhost:%d" % PORT
OUT = "/downloads/muse-etch/qa"
os.makedirs(OUT, exist_ok=True)
findings = []


def wait_port(p, t=10):
    t0 = time.time()
    while time.time() - t0 < t:
        try:
            socket.create_connection(("127.0.0.1", p), .3).close(); return True
        except OSError:
            time.sleep(.2)
    return False


srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--directory",
                        "/downloads/ninocod-v3/ui-v2"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
assert wait_port(PORT)


def st(pg):
    return pg.evaluate("window.ninocod && window.ninocod.state")


def wait(pg, expr, timeout=10000):
    pg.wait_for_function("window.ninocod && window.ninocod.state && (" + expr + ")", timeout=timeout)


def note(mode, what, ok, detail="", shot=None):
    findings.append({"mode": mode, "what": what, "ok": bool(ok), "detail": str(detail)[:400], "shot": shot})
    print(("PASS " if ok else "FAIL ") + mode + " | " + what + (" :: " + str(detail)[:300] if detail else ""))


def watch(ctx, pg, errs, bad):
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("response", lambda r: bad.append("%d %s" % (r.status, r.url.split("/")[-1])) if r.status >= 400 else None)


def room(ctx, names, lang="ar", viewport=None, seat_plan=None):
    """open one page per name, host creates, everyone joins, then the seat plan is clicked."""
    errs, bad = [], []
    pages = []
    for nm in names:
        pg = ctx.new_page()
        if viewport:
            pg.set_viewport_size(viewport)
        watch(ctx, pg, errs, bad)
        pages.append(pg)
    host = pages[0]
    host.goto(BASE)
    host.fill("#nick", names[0])
    sr.sel(host, "#lang-select", lang)
    host.click("#create-btn")
    wait(host, "window.ninocod.state.code")
    code = host.evaluate("window.ninocod.state.code")
    for pg, nm in zip(pages[1:], names[1:]):
        pg.goto(BASE); pg.fill("#nick", nm); pg.fill("#code-input", code); pg.click("#join-btn")
        wait(pg, "window.ninocod.state")
    for pg in pages:
        wait(pg, "Object.keys(window.ninocod.state.players).length===%d" % len(names))
    if seat_plan:
        for pi, seat in seat_plan:
            if seat:
                pages[pi].click("#seat-" + seat)
        time.sleep(.5)
    return pages, host, code, errs, bad


def clue(pg, word, count):
    pg.wait_for_selector("#clue-word", state="visible", timeout=8000)
    pg.fill("#clue-word", word)
    sr.sel(pg, "#clue-count", str(count))
    pg.click("#clue-btn")


def click_card(pg, idx):
    c = pg.query_selector_all("#board .card")[idx]
    c.click(); time.sleep(.2); c.click()
    return c


with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    ctx = b.new_context(viewport={"width": 1280, "height": 950})

    # ---------- 1) two players, one team (red spy + red ops)
    pages, host, code, errs, bad = room(ctx, ["Rania", "Omar"], "ar",
                                        seat_plan=[(0, "red-spy"), (1, "red-ops")])
    started = host.is_visible("#start-btn")
    hint = host.inner_text("#lobby-hint") if host.is_visible("#lobby-hint") else ""
    waiting = host.inner_text("#waiting-host") if host.is_visible("#waiting-host") else ""
    note("2p-same-team", "host start button hidden while the blue team is empty", not started,
         "start_visible=%s hint=%r waiting=%r" % (started, hint[:80], waiting[:80]))
    if started:
        host.click("#start-btn"); time.sleep(1.5)
        note("2p-same-team", "game does not start with one team", st(host)["phase"] != "game",
             "phase=%s" % st(host)["phase"])
        fb = host.evaluate("""(()=>{const vis=[...document.querySelectorAll('#lobby .hint,#lobby .err,#lobby .msg')]
            .filter(e=>e.offsetParent!==null).map(e=>e.textContent.trim()).filter(Boolean);
            return vis;})()""")
        note("2p-same-team", "clicking start with an incomplete team explains why", bool(fb), fb)
        host.screenshot(path=OUT + "/01b-2p-start-clicked.png")
    host.screenshot(path=OUT + "/01-2p-same-team-lobby.png")
    note("2p-same-team", "no console errors / bad requests", not errs and not bad, (errs + bad)[:4])
    for pg in pages: pg.close()

    # ---------- 2) two players, one per team, no operatives
    pages, host, code, errs, bad = room(ctx, ["Rania", "Salma"], "ar",
                                        seat_plan=[(0, "red-spy"), (1, "blue-spy")])
    started = host.is_visible("#start-btn")
    waiting = host.inner_text("#waiting-host") if host.is_visible("#waiting-host") else ""
    note("2p-split", "start blocked with no operatives", not started,
         "start_visible=%s waiting=%r" % (started, waiting[:90]))
    host.screenshot(path=OUT + "/02-2p-split-lobby.png")
    for pg in pages: pg.close()

    # ---------- 3) three players (one team complete, blue spy only)
    pages, host, code, errs, bad = room(ctx, ["Rania", "Omar", "Salma"], "ar",
                                        seat_plan=[(0, "red-spy"), (1, "red-ops"), (2, "blue-spy")])
    note("3p", "start blocked while blue has no operative", not host.is_visible("#start-btn"),
         "waiting=%r" % (host.inner_text("#waiting-host") if host.is_visible("#waiting-host") else ""))
    host.screenshot(path=OUT + "/03-3p-lobby.png")
    for pg in pages: pg.close()

    # ---------- 4) four players, full round to the assassin, both word packs
    for lang in ("ar", "en"):
        pages, host, code, errs, bad = room(ctx, ["Rania", "Omar", "Salma", "Badr"], lang,
                                            seat_plan=[(0, "red-spy"), (1, "red-ops"),
                                                       (2, "blue-spy"), (3, "blue-ops")])
        host.click("#start-btn")
        for pg in pages:
            wait(pg, "window.ninocod.state.phase==='game'")
        time.sleep(.8)
        s = st(host)
        note("4p-" + lang, "board dealt: 25 cards, 1 assassin, 7 neutral",
             len(s["words"]) == 25 and s["colors"].count("assassin") == 1 and s["colors"].count("neutral") == 7,
             "words=%d colors=%s" % (len(s["words"]), {c: s["colors"].count(c) for c in set(s["colors"])}))
        words = s["words"]
        arabic = sum(1 for w in words if re.search(r"[\u0600-\u06FF]", w))
        note("4p-" + lang, "word pack language is %s" % lang,
             (arabic == 25) if lang == "ar" else (arabic == 0), "arabic_words=%d/25 sample=%s" % (arabic, words[:4]))
        spyof = {"red": pages[0], "blue": pages[2]}
        opsof = {"red": pages[1], "blue": pages[3]}
        team0 = st(host)["activeTeam"]
        ops = opsof[team0]
        spy = spyof[team0]
        note("4p-" + lang, "the first turn belongs to a seated spymaster", st(host)["activeRole"] == "spy",
             "team=%s role=%s" % (team0, st(host)["activeRole"]))
        clue(spy, "T1", 2)
        wait(host, "window.ninocod.state.activeRole==='ops'")
        time.sleep(.4)
        ops.screenshot(path=OUT + "/04-4p-%s-ops-board.png" % lang)
        # hidden vs revealed face on the operative's screen
        hidden = ops.evaluate("""(()=>{const c=document.querySelectorAll('#board .card')[0];
            return {word:!!c.querySelector('.wordframe'), rules:c.querySelectorAll('.wrule').length,
                    sym:!!c.querySelector('.symwrap'), cls:c.className};})()""")
        note("4p-" + lang, "unrevealed card shows the word face with rules and no symbol",
             hidden["word"] and hidden["rules"] == 2 and not hidden["sym"], hidden)
        # spy sees the colours
        spy_shot = spy.evaluate("""(()=>{const c=document.querySelectorAll('#board .card')[0];
            return getComputedStyle(c).getPropertyValue('--c')||c.dataset.color||'';})()""")
        note("4p-" + lang, "spymaster sees the card colours", bool(spy_shot), spy_shot)
        spy.screenshot(path=OUT + "/05-4p-%s-spy-board.png" % lang)
        # reveal one card of the active team
        act = st(host)["activeTeam"]
        idx = next(i for i in range(25) if st(host)["colors"][i] == act and not st(host)["revealed"][i])
        click_card(ops, idx)
        wait(host, "window.ninocod.state.revealed[%d]===true" % idx)
        time.sleep(.6)
        rev = ops.evaluate("""(()=>{const c=document.querySelectorAll('#board .card')[%d];
            return {word:getComputedStyle(c.querySelector('.wordframe')).display,
                    sym:!!c.querySelector('.symwrap'), cls:c.className};})()""" % idx)
        note("4p-" + lang, "revealed card shows the symbol face and drops the rules",
             rev["sym"] and rev["word"] == "none", rev)
        ops.screenshot(path=OUT + "/06-4p-%s-revealed.png" % lang)
        # peek lift on the revealed card
        click_card(ops, idx)
        time.sleep(.7)
        ops.screenshot(path=OUT + "/07-4p-%s-peek.png" % lang)
        # now end the round on the assassin, from the team that is on turn
        team = st(host)["activeTeam"]
        if st(host)["activeRole"] != "ops":
            clue(spyof[team], "T2", 1)
            wait(host, "window.ninocod.state.activeRole==='ops'")
        team = st(host)["activeTeam"]
        ops = opsof[team]
        a = st(host)["colors"].index("assassin")
        click_card(ops, a)
        wait(host, "window.ninocod.state.phase==='gameover'", 10000)
        time.sleep(1.2)
        s = st(host)
        note("4p-" + lang, "assassin ends the round and the other team wins",
             s["phase"] == "gameover" and s["winner"] == ("blue" if team == "red" else "red"),
             "hit_by=%s winner=%s" % (team, s.get("winner")))
        win = pages[0]
        win.wait_for_selector("#winner-overlay .winner-card", state="visible", timeout=8000)
        time.sleep(.6)
        win.screenshot(path=OUT + "/08-4p-%s-winner.png" % lang)
        # assassin symbol actually rendered?
        asym = win.evaluate("""(()=>{const c=document.querySelectorAll('#board .card')[%d];
            const img=c.querySelector('.symink'); return img?{src:img.getAttribute('src'),
            w:img.naturalWidth,h:img.naturalHeight}:null;})()""" % a)
        note("4p-" + lang, "assassin card carries a loaded symbol image",
             bool(asym) and asym["w"] > 0, asym)
        note("4p-" + lang, "no console errors / 4xx", not errs and not bad, (errs + bad)[:5])
        for pg in pages: pg.close()

    # ---------- 5) six players: two join with no seat
    pages, host, code, errs, bad = room(ctx, ["Rania", "Omar", "Salma", "Badr", "Hana", "Tarek"], "ar",
                                        seat_plan=[(0, "red-spy"), (1, "red-ops"),
                                                   (2, "blue-spy"), (3, "blue-ops")])
    extra = pages[4]
    seat_of_extra = extra.evaluate("(()=>{const p=window.ninocod.state.players[Object.keys(window.ninocod.state.players).find(k=>window.ninocod.state.players[k].name==='Hana')];return p&&p.team;})()")
    note("6p", "the fifth and sixth players join without a seat", seat_of_extra in (None, "", False),
         "extra team=%r" % (seat_of_extra,))
    started = host.is_visible("#start-btn")
    note("6p", "host can still start with four seated", started, "start_visible=%s" % started)
    if started:
        host.click("#start-btn")
        for pg in pages:
            wait(pg, "window.ninocod.state.phase==='game'")
        time.sleep(.8)
        seen = extra.evaluate("document.querySelectorAll('#board .card').length")
        note("6p", "unseated players still see the 25-card board", seen == 25, "cards=%d" % seen)
        extra.screenshot(path=OUT + "/09-6p-unseated-view.png")
        can = extra.evaluate("(()=>{const c=document.querySelectorAll('#board .card')[0];c.click();return true;})()")
        time.sleep(.6)
        note("6p", "unseated player cannot flip a card", sum(st(host)["revealed"]) == 0,
             "revealed=%d" % sum(st(host)["revealed"]))
        note("6p", "no console errors / 4xx", not errs and not bad, (errs + bad)[:5])
    for pg in pages: pg.close()

    # ---------- 6) eight players
    pages, host, code, errs, bad = room(ctx, ["Rania", "Omar", "Salma", "Badr", "Hana", "Tarek", "Nour", "Yara"],
                                        "ar", seat_plan=[(0, "red-spy"), (1, "red-ops"),
                                                         (2, "blue-spy"), (3, "blue-ops")])
    n_players = len(st(host)["players"])
    note("8p", "all eight players are in the room", n_players == 8, "players=%d" % n_players)
    host.screenshot(path=OUT + "/10-8p-lobby.png")
    pages[7].screenshot(path=OUT + "/11-8p-extra-player-lobby.png")
    if host.is_visible("#start-btn"):
        host.click("#start-btn")
        for pg in pages:
            wait(pg, "window.ninocod.state.phase==='game'")
        time.sleep(1.0)
        note("8p", "game starts with eight in the room", st(host)["phase"] == "game", st(host)["phase"])
        pages[7].screenshot(path=OUT + "/12-8p-extra-player-game.png")
    note("8p", "no console errors / 4xx", not errs and not bad, (errs + bad)[:5])
    for pg in pages: pg.close()

    # ---------- 7) phone viewport
    mctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                         is_mobile=True, has_touch=True)
    pages, host, code, errs, bad = room(mctx, ["Rania", "Omar", "Salma", "Badr"], "ar",
                                        seat_plan=[(0, "red-spy"), (1, "red-ops"),
                                                   (2, "blue-spy"), (3, "blue-ops")])
    host.screenshot(path=OUT + "/13-mobile-lobby.png")
    over = host.evaluate("({sw:document.documentElement.scrollWidth, iw:window.innerWidth})")
    note("mobile", "lobby fits the phone width", over["sw"] <= over["iw"] + 1, over)
    host.click("#start-btn")
    for pg in pages:
        wait(pg, "window.ninocod.state.phase==='game'")
    time.sleep(1.0)
    ops = pages[1] if st(host)["activeTeam"] == "red" else pages[3]
    ops.screenshot(path=OUT + "/14-mobile-board.png")
    over = ops.evaluate("({sw:document.documentElement.scrollWidth, iw:window.innerWidth, sh:document.documentElement.scrollHeight, ih:window.innerHeight})")
    note("mobile", "board fits the phone width", over["sw"] <= over["iw"] + 1, over)
    note("mobile", "no vertical scrolling needed on the board", over["sh"] <= over["ih"] + 2, over)
    box = ops.evaluate("""(()=>{const c=document.querySelectorAll('#board .card')[0].getBoundingClientRect();
        return {w:Math.round(c.width),h:Math.round(c.height),top:Math.round(c.top),bottom:Math.round(c.bottom)};})()""")
    note("mobile", "card size on the phone board", box["w"] > 40 and box["bottom"] <= 844, box)
    mteam = st(host)["activeTeam"]
    clue(pages[0] if mteam == "red" else pages[2], "M1", 2)
    wait(host, "window.ninocod.state.activeRole==='ops'")
    time.sleep(.4)
    ops.screenshot(path=OUT + "/15-mobile-clue-panel.png")
    idx = next(i for i in range(25) if st(host)["colors"][i] == mteam)
    click_card(ops, idx)
    wait(host, "window.ninocod.state.revealed[%d]===true" % idx)
    time.sleep(.8)
    ops.screenshot(path=OUT + "/16-mobile-peek.png")
    note("mobile", "no console errors / 4xx", not errs and not bad, (errs + bad)[:5])
    for pg in pages: pg.close()

    b.close()

srv.terminate()
json.dump(findings, open(OUT + "/findings.json", "w"), ensure_ascii=False, indent=1)
print("\n%d checks, %d failed" % (len(findings), sum(1 for f in findings if not f["ok"])))
