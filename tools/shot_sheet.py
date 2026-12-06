# LEGACY REFERENCE (2026-12-06 review, not executable as is): screenshots symsheet.html, which loads symlib.js (old SVG symbols) and the removed root style.css.
# Evidence and status: ROADMAP.md, "Needs review after the 2026-12-06 cleanup". Kept on purpose; nothing deleted.
import json
from playwright.sync_api import sync_playwright
D='/downloads/ninocod-v3/shots/'
with sync_playwright() as pw:
    b=pw.chromium.launch()
    ctx=b.new_context(viewport={"width":1000,"height":1200}, device_scale_factor=2)
    p=ctx.new_page()
    p.goto("file:///downloads/ninocod-v3/symsheet.html")
    p.wait_for_function("window.__ready===true", timeout=15000)
    p.wait_for_timeout(600)
    print("size", p.evaluate("()=>[document.body.scrollWidth, document.body.scrollHeight]"))
    p.screenshot(path=D+'sym-sheet-desktop.png', full_page=True)
    # phone row clip
    box=p.evaluate("""()=>{const rows=[...document.querySelectorAll('.row.phone')];const r=rows[0].getBoundingClientRect();
        return {x:Math.round(r.x)-6,y:Math.round(r.y)-6,width:Math.round(r.width)+12,height:Math.round(r.height)+12};}""")
    p.screenshot(path=D+'sym-sheet-phone.png', clip=box)
    print("phone box", box)
    ctx.close(); b.close()
