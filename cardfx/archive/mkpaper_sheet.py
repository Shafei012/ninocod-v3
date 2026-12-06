#!/usr/bin/env python3
"""Three Muse paper candidates for the client word card, one labelled sheet.

Each column is the same BAKER card (680x460) with the same deckled edge, so the
only thing that changes is the paper texture. Paper files come from
/downloads/muse-library (Muse paper textures).

Usage:
  python3 mkpaper_sheet.py --out /downloads/ninocod-paper-sheet.png
"""
import argparse
import base64
import os
import sys

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
UI = os.path.dirname(HERE)
FONT_DIR = os.path.join(UI, "themes", "engraver", "fonts")
MUSE = "/downloads/muse-library"

PAPERS = [
    ("A", "cold-press-paper-texture"),
    ("B", "laid-paper-texture"),
    ("C", "parchment-texture"),
]

CARD_W, CARD_H = 680, 460
GAP = 64
MARGIN = 64
HEADER = 118
LABEL = 104
SHEET_W = MARGIN * 2 + CARD_W * 3 + GAP * 2
SHEET_H = HEADER + CARD_H + LABEL


def find_paper(name):
    for f in sorted(os.listdir(MUSE)):
        if f.startswith(name) and f.endswith(".png"):
            return os.path.join(MUSE, f)
    return None


def b64(path):
    with open(path, "rb") as fh:
        return base64.b64encode(fh.read()).decode()


def font(name):
    p = os.path.join(FONT_DIR, name)
    if not os.path.exists(p):
        sys.exit(f"missing font {p}")
    return b64(p)


def deckle_points(seed=3, step=26):
    """Deterministic wobbly rectangle for the torn/deckled paper edge.

    Three superimposed sine waves per edge (so the tear has big and small
    waves, not noise) plus a little jitter, giving a 0-9 px irregular edge.
    """
    import math

    def edge(n, length, phase):
        pts = []
        for i in range(n + 1):
            t = i / n
            off = (5.4
                   + 3.4 * math.sin(2 * math.pi * 2.1 * t + phase)
                   + 2.1 * math.sin(2 * math.pi * 5.3 * t + phase * 1.7)
                   + 1.0 * math.sin(2 * math.pi * 11.0 * t + phase * 2.3))
            pts.append((t * length, max(0.6, off)))
        return pts

    w, h = CARD_W, CARD_H
    nx = max(8, int(w / step))
    ny = max(8, int(h / step))

    out = []
    for t, off in edge(nx, w, seed * 0.7):           # top edge, inward
        out.append((t, off))
    for t, off in edge(ny, h, seed * 1.3 + 1.1):     # right edge
        out.append((w - off, t))
    for t, off in edge(nx, w, seed * 1.9 + 2.2):     # bottom edge
        out.append((w - t, h - off))
    for t, off in edge(ny, h, seed * 2.7 + 3.3):     # left edge
        out.append((off, h - t))
    return " ".join(f"{px:.1f}px {py:.1f}px" for px, py in out)


def build_html(columns, word="BAKER"):
    cormorant = font("cormorant-latin-700.woff2")
    inter = font("inter-latin-400-normal.woff2") if os.path.exists(
        os.path.join(FONT_DIR, "inter-latin-400-normal.woff2")) else None
    inter_css = ""
    if inter:
        inter_css = ("@font-face{font-family:'Inter';src:url(data:font/woff2;base64,"
                     f"{inter}) format('woff2');font-weight:400;}}")

    cols_html = []
    for label, paper_name, paper_file in columns:
        cols_html.append(f"""
      <div class="col">
        <div class="stage">
          <div class="shadow"></div>
          <div class="card" style="background-image:url(data:image/png;base64,{b64(paper_file)})">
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
          </div>
        </div>
        <div class="cap"><span class="tag">{label}</span> {paper_name}</div>
        <div class="sub">deckled edge</div>
      </div>""")

    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Cormorant';src:url(data:font/woff2;base64,{cormorant}) format('woff2');font-weight:700;}}
{inter_css}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{SHEET_W}px;height:{SHEET_H}px;background:#171614;}}
.sheet{{width:{SHEET_W}px;height:{SHEET_H}px;padding:{MARGIN // 2}px {MARGIN}px 0;}}
.head{{font-family:'Inter',sans-serif;color:#cfc6b4;font-size:19px;letter-spacing:.06em;margin-bottom:10px}}
.head b{{color:#f3ead8;font-weight:400}}
.head .note{{color:#8d8474;font-size:16px;margin-left:14px}}
.row{{display:flex;gap:{GAP}px}}
.col{{width:{CARD_W}px}}
.stage{{position:relative;width:{CARD_W}px;height:{CARD_H}px}}
.shadow,.card{{position:absolute;inset:0;clip-path:var(--deckle);}}
.shadow{{background:#000;filter:blur(16px);transform:translate(0,10px);opacity:.62}}
.card{{background-size:cover;background-position:center;overflow:hidden}}
.glow{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 48%, rgba(255,250,236,.30) 0%, rgba(255,250,236,0) 62%)}}
.vign{{position:absolute;inset:0;box-shadow:inset 0 0 46px rgba(118,88,52,.18), inset 0 0 2px rgba(90,66,38,.35)}}
.rule{{position:absolute;left:50%;transform:translateX(-50%);height:0;border-top:1.4px solid #6b5334}}
.rule.top{{top:126px;width:404px}}
.rule.bot{{top:326px;width:404px}}
.dot{{position:absolute;width:5px;height:5px;border-radius:50%;background:#6b5334;transform:translate(-50%,-50%)}}
.dot.mid{{opacity:.75;width:4px;height:4px}}
.word{{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);font-family:'Cormorant',serif;
  font-weight:700;font-size:92px;letter-spacing:.12em;color:#2b2119;text-align:center;text-indent:.12em}}
.cap{{font-family:'Inter',sans-serif;color:#e8dfcc;font-size:18px;margin-top:18px}}
.cap .tag{{display:inline-block;background:#e8dfcc;color:#171614;border-radius:4px;padding:1px 8px;margin-right:8px;font-size:16px}}
.sub{{font-family:'Inter',sans-serif;color:#8d8474;font-size:15px;margin-top:6px;letter-spacing:.04em}}
</style></head><body>
<div class="sheet">
  <div class="head"><b>BAKER</b> — client word card, 680×460 · three Muse paper candidates
    <span class="note">same card, same deckled edge in all three; only the paper changes</span></div>
  <div class="row">{''.join(cols_html)}</div>
</div>
<script>
  document.querySelectorAll('.shadow,.card').forEach(function(el){{
    el.style.setProperty('--deckle', 'polygon({deckle_points()})');
  }});
</script>
</body></html>"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/downloads/ninocod-paper-sheet.png")
    args = ap.parse_args()

    columns = []
    for label, name in PAPERS:
        p = find_paper(name)
        if not p:
            sys.exit(f"paper not found: {name}")
        columns.append((label, name, p))

    html = build_html(columns)
    tmp = "/tmp/_paper_sheet.html"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(html)

    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        pg = b.new_page(viewport={"width": SHEET_W, "height": SHEET_H}, device_scale_factor=2)
        pg.goto("file://" + tmp)
        pg.wait_for_timeout(900)
        pg.screenshot(path=args.out)
        b.close()
    print(f"wrote {args.out} ({SHEET_W}x{SHEET_H} @2x)")


if __name__ == "__main__":
    main()
