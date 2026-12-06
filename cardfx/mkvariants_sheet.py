#!/usr/bin/env python3
"""Six numbered card directions, one sheet, so Mohamed can pick by number.

Every card is 680x460, word BAKER, on the dark ground. Constants kept in all six:
cream paper, deckled edge, two thin rules with end dots, serif word, no bottom strip.
"""
import base64
import os
import random
import sys

from PIL import Image, ImageFilter, ImageEnhance
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from mkbaker_deckle import CARD_W, CARD_H, deckle, find_paper, b64  # noqa: E402

FONT_DIR = os.path.join(os.path.dirname(HERE), "themes", "engraver", "fonts")

VARIANTS = [
    dict(n=1, name="H1 baseline", step=13, radius=40, depth=(2.2, 14.0), k=3, seed=5,
         blur=1.9, warm=(247, 235, 210), warm_amt=0.34,
         shadow="drop-shadow(0 4px 18px rgba(0,0,0,.42)) drop-shadow(0 0 30px rgba(0,0,0,.38))",
         size=88, track=.17, ink="#4a3728", word_shadow="0 0 .4px rgba(63,47,30,.30)",
         rules=520, overlay=""),
    dict(n=2, name="Rough handmade paper", step=17, radius=34, depth=(3.0, 22.0), k=2, seed=21,
         blur=0.4, warm=(246, 232, 204), warm_amt=0.16, contrast=1.16,
         shadow="drop-shadow(0 5px 20px rgba(0,0,0,.44)) drop-shadow(0 0 26px rgba(0,0,0,.34))",
         size=88, track=.17, ink="#4a3728", word_shadow="0 0 .4px rgba(63,47,30,.30)",
         rules=520,
         overlay="radial-gradient(ellipse at 28% 22%, rgba(214,192,156,.28) 0%, rgba(214,192,156,0) 46%),"
                 "radial-gradient(ellipse at 74% 78%, rgba(206,184,148,.30) 0%, rgba(206,184,148,0) 42%)"),
    dict(n=3, name="Clean fine paper, real depth", step=9, radius=44, depth=(1.0, 5.5), k=4, seed=33,
         blur=2.6, warm=(248, 237, 214), warm_amt=0.46,
         shadow="drop-shadow(0 20px 44px rgba(0,0,0,.62)) drop-shadow(0 0 26px rgba(0,0,0,.40))",
         size=88, track=.17, ink="#4a3728", word_shadow="0 0 .4px rgba(63,47,30,.25)",
         rules=520, overlay=""),
    dict(n=4, name="Aged and stained", step=15, radius=38, depth=(2.6, 17.0), k=3, seed=47,
         blur=1.2, warm=(232, 210, 172), warm_amt=0.30,
         shadow="drop-shadow(0 6px 22px rgba(0,0,0,.46)) drop-shadow(0 0 26px rgba(0,0,0,.34))",
         size=88, track=.17, ink="#4b3421", word_shadow="0 0 .4px rgba(63,47,30,.30)",
         rules=520,
         overlay="radial-gradient(ellipse at 50% 50%, rgba(255,247,228,.22) 0%, rgba(255,247,228,0) 58%),"
                 "radial-gradient(ellipse at 12% 88%, rgba(150,112,62,.22) 0%, rgba(150,112,62,0) 40%),"
                 "radial-gradient(ellipse at 88% 14%, rgba(150,112,62,.20) 0%, rgba(150,112,62,0) 38%)",
         foxing=True),
    dict(n=5, name="Letterpress", step=12, radius=40, depth=(2.0, 12.0), k=3, seed=59,
         blur=2.0, warm=(246, 234, 208), warm_amt=0.36,
         shadow="drop-shadow(0 5px 18px rgba(0,0,0,.42)) drop-shadow(0 0 26px rgba(0,0,0,.34))",
         size=88, track=.17, ink="#3a2a1c",
         word_shadow="0 1.2px 0 rgba(255,252,242,.65), 0 -1px 1.4px rgba(70,50,32,.55), 0 0 .6px rgba(70,50,32,.45)",
         rules=520, overlay=""),
    dict(n=6, name="Big word, tight tracking", step=13, radius=40, depth=(2.2, 14.0), k=3, seed=5,
         blur=1.9, warm=(247, 235, 210), warm_amt=0.34,
         shadow="drop-shadow(0 4px 18px rgba(0,0,0,.42)) drop-shadow(0 0 30px rgba(0,0,0,.38))",
         size=132, track=.02, ink="#412f1f", word_shadow="0 0 .4px rgba(63,47,30,.30)",
         rules=430, overlay=""),
]

SCALE = 0.62
SLOT_W = int(CARD_W * SCALE)
SLOT_H = int(CARD_H * SCALE)
GAP = 30
PAD = 40
COLS = 3
SHEET_W = PAD * 2 + COLS * SLOT_W + (COLS - 1) * GAP
SHEET_H = PAD + 74 + 2 * (SLOT_H + 74) + PAD


def paper_for(v, base):
    im = Image.open(base).convert("RGB")
    im = im.filter(ImageFilter.GaussianBlur(v["blur"]))
    warm = Image.new("RGB", im.size, v["warm"])
    im = Image.blend(im, warm, v["warm_amt"])
    if v.get("contrast"):
        im = ImageEnhance.Contrast(im).enhance(v["contrast"])
    out = f"/tmp/_paper_v{v['n']}.png"
    im.save(out)
    return out


def foxing_layer(seed=7, n=26):
    """Small brown age spots, drawn as an SVG overlay."""
    rnd = random.Random(seed)
    parts = []
    for _ in range(n):
        x = rnd.uniform(4, 96)
        y = rnd.uniform(4, 96)
        r = rnd.uniform(0.6, 2.6)
        o = rnd.uniform(0.10, 0.26)
        parts.append(f'<circle cx="{x:.1f}%" cy="{y:.1f}%" r="{r:.1f}" fill="rgba(139,101,55,{o:.2f})"/>')
    return "".join(parts)


def card(v):
    clip = deckle(seed=v["seed"], step=v["step"], radius=v["radius"], depth=v["depth"], k=v["k"])
    paper = b64(paper_for(v, find_paper("cold-press-paper-texture")))
    fox = ""
    if v.get("foxing"):
        fox = (f'<svg class="fox" viewBox="0 0 100 100" preserveAspectRatio="none">{foxing_layer()}</svg>')
    return f"""<div class="slot">
  <div class="cardwrap"><div class="card" style="clip-path:{clip};filter:{v['shadow']}">
    <div class="paper" style="background-image:url(data:image/png;base64,{paper})"></div>
    {f'<div class="overlay" style="background:{v["overlay"]}"></div>' if v["overlay"] else ''}
    {fox}
    <div class="glow"></div>
    <div class="vign"></div>
    <div class="rule top" style="width:{v['rules']}px"></div>
    <div class="rule bot" style="width:{v['rules']}px"></div>
    <div class="dot" style="left:50%;top:132px;display:none"></div>
    <div class="dot" style="left:11.2%;top:132px"></div>
    <div class="dot" style="left:88.8%;top:132px"></div>
    <div class="dot" style="left:11.2%;top:322px"></div>
    <div class="dot" style="left:88.8%;top:322px"></div>
    <div class="dot mid" style="left:50%;top:322px"></div>
    <div class="word" style="font-size:{v['size']}px;letter-spacing:{v['track']}em;text-indent:{v['track']}em;
      color:{v['ink']};text-shadow:{v['word_shadow']}">BAKER</div>
  </div></div>
  <div class="cap"><span class="num">{v['n']}</span> {v['name']}</div>
</div>"""


def build_html():
    cards = "".join(card(v) for v in VARIANTS)
    corm = b64(os.path.join(FONT_DIR, "cormorant-latin-700.woff2"))
    inter = b64(os.path.join(FONT_DIR, "inter-latin-400-normal.woff2")) if os.path.exists(
        os.path.join(FONT_DIR, "inter-latin-400-normal.woff2")) else corm
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Cormorant';src:url(data:font/woff2;base64,{corm}) format('woff2');font-weight:700}}
@font-face{{font-family:'Inter';src:url(data:font/woff2;base64,{inter}) format('woff2');font-weight:400}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{SHEET_W}px;height:{SHEET_H}px;background:#26221d}}
.sheet{{width:{SHEET_W}px;height:{SHEET_H}px;padding:{PAD}px}}
.head{{font-family:'Inter',sans-serif;color:#cfc6b4;font-size:19px;letter-spacing:.05em;margin-bottom:16px}}
.head b{{color:#f3ead8;font-weight:400}}
.head span{{color:#8d8474;font-size:15px;margin-left:12px}}
.grid{{display:grid;grid-template-columns:repeat({COLS},{SLOT_W}px);gap:{GAP}px}}
.slot{{width:{SLOT_W}px}}
.cardwrap{{width:{SLOT_W}px;height:{SLOT_H}px;position:relative}}
.card{{position:absolute;top:0;left:0;width:{CARD_W}px;height:{CARD_H}px;transform:scale({SCALE});transform-origin:top left}}
.paper,.overlay,.glow,.vign{{position:absolute;inset:0}}
.paper{{background-size:cover;background-position:center}}
.fox{{position:absolute;inset:0;width:100%;height:100%}}
.glow{{background:radial-gradient(ellipse at 50% 48%, rgba(255,250,236,.24) 0%, rgba(255,250,236,0) 62%)}}
.vign{{box-shadow:inset 0 0 3.5px rgba(255,251,238,.70), inset 0 0 30px rgba(118,88,52,.10)}}
.rule{{position:absolute;left:50%;transform:translateX(-50%);height:0;border-top:1.4px solid #6b5334}}
.rule.top{{top:132px}}
.rule.bot{{top:322px}}
.dot{{position:absolute;width:5px;height:5px;border-radius:50%;background:#6b5334;transform:translate(-50%,-50%)}}
.dot.mid{{opacity:.75;width:4px;height:4px}}
.word{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);font-family:'Cormorant',serif;
  font-weight:700;white-space:nowrap}}
.cap{{font-family:'Inter',sans-serif;color:#e8dfcc;font-size:17px;margin-top:12px;height:26px}}
.cap .num{{display:inline-block;background:#e8dfcc;color:#26221d;border-radius:4px;padding:1px 9px;margin-right:8px;font-size:15px}}
</style></head><body>
<div class="sheet">
  <div class="head"><b>Six card directions</b> — BAKER, 680×460, all on the same ground
    <span>constants: cream paper, deckled edge, two rules with end dots, serif word, no bottom strip</span></div>
  <div class="grid">{cards}</div>
</div></body></html>"""


def main():
    html = build_html()
    tmp = "/tmp/_variants.html"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(html)
    out = "/downloads/ninocod-card-directions.png"
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        pg = b.new_page(viewport={"width": SHEET_W, "height": SHEET_H}, device_scale_factor=2)
        pg.goto("file://" + tmp)
        pg.wait_for_timeout(1000)
        pg.screenshot(path=out)
        b.close()
    print("wrote", out, SHEET_W, SHEET_H)


if __name__ == "__main__":
    main()
