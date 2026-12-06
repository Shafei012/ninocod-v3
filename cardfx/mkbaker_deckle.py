#!/usr/bin/env python3
"""Client word card in the chosen row-4 style: deckled cream paper, faint
scratches, soft shadow off a dark ground.

Outputs:
  --card     the card asset, 680x460 @2x, transparent outside the torn edge
  --preview  the same card on a dark ground with its shadow, for judging

Paper comes from /downloads/muse-library (Muse paper textures).
"""
import argparse
import base64
import math
import os
import sys

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
UI = os.path.dirname(HERE)
FONT_DIR = os.path.join(UI, "themes", "engraver", "fonts")
MUSE = "/downloads/muse-library"

CARD_W, CARD_H = 680, 460


def find_paper(name):
    for f in sorted(os.listdir(MUSE)):
        if f.startswith(name) and f.endswith(".png"):
            return os.path.join(MUSE, f)
    return None


def b64(path):
    with open(path, "rb") as fh:
        return base64.b64encode(fh.read()).decode()


def deckle(seed=3.0, step=7):
    """Torn paper edge: three sine waves per edge plus jitter, 0.6-9 px deep."""
    w, h = CARD_W, CARD_H

    def off(t, phase):
        return max(0.6, 5.4
                   + 3.4 * math.sin(2 * math.pi * 2.1 * t + phase)
                   + 2.1 * math.sin(2 * math.pi * 5.3 * t + phase * 1.7)
                   + 1.0 * math.sin(2 * math.pi * 11.0 * t + phase * 2.3))

    nx = max(8, int(w / step))
    ny = max(8, int(h / step))
    pts = []
    for i in range(nx + 1):
        t = i / nx
        pts.append((t * w, off(t, seed * 0.7)))
    for i in range(1, ny + 1):
        t = i / ny
        pts.append((w - off(t, seed * 1.3 + 1.1), t * h))
    for i in range(1, nx + 1):
        t = i / nx
        pts.append((w - t * w, h - off(t, seed * 1.9 + 2.2)))
    for i in range(1, ny):
        t = i / ny
        pts.append((off(t, seed * 2.7 + 3.3), h - t * h))
    # polygon() needs comma-separated coordinate pairs
    return "polygon(" + ", ".join(f"{x:.1f}px {y:.1f}px" for x, y in pts) + ")"


def card_html(paper_file, word):
    cormorant = b64(os.path.join(FONT_DIR, "cormorant-latin-700.woff2"))
    paper = b64(paper_file)
    clip = deckle()
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Cormorant';src:url(data:font/woff2;base64,{cormorant}) format('woff2');font-weight:700;}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{CARD_W}px;height:{CARD_H}px;background:transparent}}
.card{{position:relative;width:{CARD_W}px;height:{CARD_H}px;overflow:hidden;
  background-image:url(data:image/png;base64,{paper});background-size:cover;background-position:center;
  clip-path:{clip};}}
.glow{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 48%, rgba(255,250,236,.28) 0%, rgba(255,250,236,0) 62%)}}
.vign{{position:absolute;inset:0;box-shadow:inset 0 0 44px rgba(118,88,52,.17), inset 0 0 2px rgba(90,66,38,.30)}}
.rule{{position:absolute;left:50%;transform:translateX(-50%);height:0;border-top:1.4px solid #6b5334}}
.rule.top{{top:126px;width:404px}}
.rule.bot{{top:326px;width:404px}}
.dot{{position:absolute;width:5px;height:5px;border-radius:50%;background:#6b5334;transform:translate(-50%,-50%)}}
.dot.mid{{opacity:.75;width:4px;height:4px}}
.word{{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);font-family:'Cormorant',serif;
  font-weight:700;font-size:92px;letter-spacing:.12em;color:#2b2119;text-align:center;text-indent:.12em}}
</style></head><body>
<div class="card">
  <div class="glow"></div>
  <div class="vign"></div>
  <div class="rule top"></div>
  <div class="rule bot"></div>
  <div class="dot" style="left:13.8%;top:126px"></div>
  <div class="dot" style="left:86.2%;top:126px"></div>
  <div class="dot" style="left:13.8%;top:326px"></div>
  <div class="dot" style="left:86.2%;top:326px"></div>
  <div class="dot mid" style="left:50%;top:326px"></div>
  <div class="word">{word}</div>
</div></body></html>"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--word", default="BAKER")
    ap.add_argument("--paper", default="cold-press-paper-texture")
    ap.add_argument("--card", default="/downloads/ninocod-baker-card.png")
    ap.add_argument("--preview", default="/downloads/ninocod-baker-preview.png")
    args = ap.parse_args()

    paper = find_paper(args.paper)
    if not paper:
        sys.exit(f"paper not found: {args.paper}")

    tmp = "/tmp/_baker_card.html"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(card_html(paper, args.word.upper()))

    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        # the asset: transparent outside the torn edge
        pg = b.new_page(viewport={"width": CARD_W, "height": CARD_H}, device_scale_factor=2)
        pg.goto("file://" + tmp)
        pg.wait_for_timeout(700)
        pg.screenshot(path=args.card, omit_background=True)
        pg.close()

        # the preview: card on a dark ground with its own shadow
        prev = f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:920px;height:700px;background:#171614}}
.stage{{position:relative;width:920px;height:700px;display:flex;align-items:center;justify-content:center}}
.cardwrap{{position:relative;width:{CARD_W}px;height:{CARD_H}px}}
.cardwrap img{{position:relative;width:100%;height:100%;display:block;
  filter:drop-shadow(0 14px 34px rgba(0,0,0,.40)) drop-shadow(0 3px 7px rgba(0,0,0,.30))}}
</style></head><body><div class="stage"><div class="cardwrap">
  <img src="data:image/png;base64,{b64(args.card)}">
</div></div></body></html>"""
        with open("/tmp/_baker_preview.html", "w", encoding="utf-8") as fh:
            fh.write(prev)
        pg2 = b.new_page(viewport={"width": 920, "height": 700}, device_scale_factor=2)
        pg2.goto("file:///tmp/_baker_preview.html")
        pg2.wait_for_timeout(800)
        pg2.screenshot(path=args.preview)
        b.close()
    print(f"card {args.card}\npreview {args.preview}")


if __name__ == "__main__":
    main()
