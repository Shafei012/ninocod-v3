#!/usr/bin/env python3
"""Build a client word card from a Muse design (no code-drawn art).

Sample: English client word card, word BAKER, 680x460.
Paper comes from /downloads/muse-library (Muse paper textures), the type is
Cormorant Garamond, and the only drawn elements are the two thin rules with
their end dots that the approved reference shows.

Usage:
  python3 mkcard_muse.py --word BAKER --out /downloads/ninocod-baker-sample.png
"""
import argparse
import base64
import os
import sys

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
UI = os.path.dirname(HERE)
FONT = os.path.join(UI, "themes", "engraver", "fonts", "cormorant-latin-700.woff2")
MUSE = "/downloads/muse-library"
PAPERS = ["cold-press-paper-texture", "laid-paper-texture", "parchment-texture"]

W, H = 680, 460


def paper_path(name):
    for f in sorted(os.listdir(MUSE)):
        if f.startswith(name) and f.endswith(".png"):
            return os.path.join(MUSE, f)
    return None


def b64(path):
    with open(path, "rb") as fh:
        return base64.b64encode(fh.read()).decode()


def build_html(word, paper):
    font_b64 = b64(FONT)
    paper_b64 = b64(paper)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Cormorant';src:url(data:font/woff2;base64,{font_b64}) format('woff2');font-weight:700;}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px}}
.card{{position:relative;width:{W}px;height:{H}px;overflow:hidden;
  background-image:url(data:image/png;base64,{paper_b64});
  background-size:cover;background-position:center;}}
/* a breath of warm light in the middle, the paper stays visible */
.card:after{{content:'';position:absolute;inset:0;
  background:radial-gradient(ellipse at 50% 48%, rgba(255,250,236,.34) 0%, rgba(255,250,236,0) 62%);}}
.inner{{position:absolute;inset:0;
  box-shadow:inset 0 0 42px rgba(118,88,52,.16), inset 0 0 2px rgba(90,66,38,.35);}}
.word{{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);
  font-family:'Cormorant',serif;font-weight:700;font-size:92px;letter-spacing:.12em;
  color:#2b2119;text-align:center;text-indent:.12em;}}
.rule{{position:absolute;left:50%;transform:translateX(-50%);height:0;
  border-top:1.4px solid #6b5334;}}
.rule.top{{top:126px;width:404px}}
.rule.bot{{top:326px;width:404px}}
.dot{{position:absolute;width:5px;height:5px;border-radius:50%;background:#6b5334;transform:translate(-50%,-50%)}}
.dot.mid{{opacity:.75;width:4px;height:4px}}
</style></head><body>
<div class="card">
  <div class="inner"></div>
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
    ap.add_argument("--out", default="/downloads/ninocod-baker-sample.png")
    ap.add_argument("--paper", default=PAPERS[0])
    args = ap.parse_args()

    paper = paper_path(args.paper)
    if not paper:
        sys.exit(f"paper not found in {MUSE}: {args.paper}")

    html = build_html(args.word.upper(), paper)
    tmp = "/tmp/_card_muse.html"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(html)

    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
        pg.goto("file://" + tmp)
        pg.wait_for_timeout(600)
        pg.screenshot(path=args.out)
        b.close()
    print(f"wrote {args.out} from {os.path.basename(paper)}")


if __name__ == "__main__":
    main()
