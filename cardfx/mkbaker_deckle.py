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


def deckle(seed=5, step=16, radius=46, depth=(2.0, 20.0), k=2):
    """Torn paper edge: rounded-rect boundary pushed in by smoothed noise.

    The noise is a random walk averaged over a few neighbours, so the edge is
    irregular (not a repeating wave) but still continuous.
    """
    import random

    w, h = CARD_W, CARD_H
    rnd = random.Random(seed)
    base = []

    def arc(cx, cy, a0, a1):
        n = max(3, int(abs(a1 - a0) * radius / step))
        for i in range(n + 1):
            a = a0 + (a1 - a0) * i / n
            base.append((cx + radius * math.cos(a), cy + radius * math.sin(a)))

    def line(x0, y0, x1, y1):
        n = max(2, int(math.hypot(x1 - x0, y1 - y0) / step))
        for i in range(1, n + 1):
            base.append((x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n))

    line(radius, 0, w - radius, 0)
    arc(w - radius, radius, -math.pi / 2, 0)
    line(w, radius, w, h - radius)
    arc(w - radius, h - radius, 0, math.pi / 2)
    line(w - radius, h, radius, h)
    arc(radius, h - radius, math.pi / 2, math.pi)
    line(0, h - radius, 0, radius)
    arc(radius, radius, math.pi, 3 * math.pi / 2)

    raw = [rnd.uniform(0, 1) for _ in base]
    n = len(raw)
    noise = []
    for i in range(n):
        win = [raw[(i + j) % n] for j in range(-k, k + 1)]
        noise.append(sum(win) / len(win))

    lo, hi = depth
    pts = []
    for i, (x, y) in enumerate(base):
        x2, y2 = base[(i + 1) % n]
        x0, y0 = base[(i - 1) % n]
        dx, dy = x2 - x0, y2 - y0
        ln = math.hypot(dx, dy) or 1.0
        nx, ny = dy / ln, -dx / ln
        d = lo + (hi - lo) * noise[i]
        pts.append((x - nx * d, y - ny * d))
    return "polygon(" + ", ".join(f"{x:.1f}px {y:.1f}px" for x, y in pts) + ")"


def soften_paper(path, out="/tmp/_paper_soft.png"):
    """Soften the fibres so they do not read as scratches at 680x460, and warm it."""
    from PIL import Image, ImageFilter, ImageDraw
    im = Image.open(path).convert("RGB")
    im = im.filter(ImageFilter.GaussianBlur(1.9))
    warm = Image.new("RGB", im.size, (236, 223, 199))
    im = Image.blend(im, warm, 0.46)

    import random
    rnd = random.Random(4)
    # mottling: low-frequency tone variation
    small = Image.new("L", (44, 30))
    small.putdata([rnd.randint(0, 255) for _ in range(44 * 30)])
    mott = small.resize(im.size, Image.BICUBIC).filter(ImageFilter.GaussianBlur(7))
    light = Image.eval(im, lambda v: min(255, int(v * 1.010)))
    dark = Image.eval(im, lambda v: int(v * 0.991))
    im = Image.composite(light, dark, mott.point(lambda v: 255 if v > 128 else 0))

    import numpy as _np
    arr = _np.asarray(im).astype(_np.float32)
    _lum = arr.mean(axis=2, keepdims=True)
    arr = arr * 0.90 + _lum * 0.10
    # match H1 paper mean exactly (230,215,184)
    arr = arr + (_np.array([235.0, 218.0, 184.0]) - arr.reshape(-1, 3).mean(axis=0))
    arr = _np.clip(arr, 0, 255).astype(_np.int16)
    g = _np.random.default_rng(7).normal(0, 6.5, arr.shape[:2])[..., None]
    im = Image.fromarray(_np.clip(arr + g, 0, 255).astype(_np.uint8))

    d = ImageDraw.Draw(im)
    for _ in range(64):
        x = rnd.uniform(8, im.size[0] - 8)
        y = rnd.uniform(8, im.size[1] - 8)
        r = rnd.uniform(0.4, 0.9)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(199, 176, 143))

    w, h = im.size
    pts = [(int(w * 0.32), int(h * 0.11)), (int(w * 0.42), int(h * 0.128)), (int(w * 0.53), int(h * 0.145))]
    d.line([(p[0], p[1] + 2) for p in pts], fill=(226, 210, 184), width=2)
    d.line(pts, fill=(250, 246, 234), width=1)

    im.save(out)
    return out


def deckle_points(clip):
    body = clip[len("polygon("):-1]
    pts = []
    for chunk in body.split(","):
        x, y = chunk.strip().replace("px", "").split()
        pts.append(f"{float(x):.1f},{float(y):.1f}")
    return " ".join(pts)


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
.rim{{position:absolute;inset:0;pointer-events:none}}
.glow{{position:absolute;inset:0;background:radial-gradient(ellipse 72% 68% at 50% 48%, rgba(255,249,232,.30) 0%, rgba(255,249,232,.12) 55%, rgba(255,249,232,0) 82%)}}
.vign{{position:absolute;inset:0;box-shadow:inset 0 0 6px rgba(255,255,250,.95), inset 0 0 22px rgba(255,250,232,.50), inset 0 0 34px rgba(120,92,56,.07)}}
.rule{{position:absolute;left:50%;transform:translateX(-50%);height:0;border-top:2px solid #b4a382}}
.rule.top{{top:156px;width:335px}}
.rule.bot{{top:301px;width:335px}}
.dot{{position:absolute;width:5px;height:5px;border-radius:50%;background:#b4a382;transform:translate(-50%,-50%)}}
.dot.mid{{opacity:.75;width:4px;height:4px}}
.word{{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);font-family:'Cormorant',serif;text-shadow:0 0 .4px rgba(63,47,30,.30);
  font-weight:700;font-size:86px;letter-spacing:.025em;color:#342518;text-align:center;text-indent:.025em}}
</style></head><body>
<div class="card">
  <svg class="rim" width="{CARD_W}" height="{CARD_H}" viewBox="0 0 {CARD_W} {CARD_H}"><polygon points="{deckle_points(clip)}" fill="none" stroke="rgba(255,252,240,.52)" stroke-width="10" stroke-linejoin="round"/></svg>
  <div class="glow"></div>
  <div class="vign"></div>
  <div class="rule top"></div>
  <div class="rule bot"></div>
  <div class="dot" style="left:25%;top:166px"></div>
  <div class="dot" style="left:75%;top:166px"></div>
  <div class="dot" style="left:25%;top:311px"></div>
  <div class="dot" style="left:75%;top:311px"></div>
  <div class="dot mid" style="left:50%;top:311px"></div>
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
    paper = soften_paper(paper)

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
html,body{{width:920px;height:700px;background:#26221d}}
.stage{{position:relative;width:920px;height:700px;display:flex;align-items:center;justify-content:center}}
.cardwrap{{position:relative;width:{CARD_W}px;height:{CARD_H}px}}
.cardwrap img{{position:relative;width:100%;height:100%;display:block;
  filter:drop-shadow(0 10px 34px rgba(0,0,0,.50)) drop-shadow(0 0 44px rgba(0,0,0,.42))}}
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
