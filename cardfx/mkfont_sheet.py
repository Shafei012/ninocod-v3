#!/usr/bin/env python3
"""Six fonts close to Cormorant Garamond, rendered on the H1 card.

One labelled sheet: each column is the chosen H1 card (deckled cream paper, two
rules with end dots) with BAKER and SAXOPHONE in that font, so the comparison is
on the card itself, not in a font list.

Cormorant Garamond is column 1 as the reference. Nothing here changes the
chosen H1 font.
"""
import base64
import os
import sys

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from mkbaker_deckle import CARD_W, CARD_H, deckle, find_paper, b64  # noqa: E402

FONT_DIR = os.path.join(os.path.dirname(HERE), "themes", "engraver", "fonts")
CMP = "/downloads/fontcmp"

# label, css family, file, licence note, one-line verdict
FONTS = [
    ("Cormorant Garamond", "F0", os.path.join(FONT_DIR, "cormorant-latin-700.woff2"),
     "OFL 1.1 · the chosen H1", "the reference"),
    ("EB Garamond", "F1", os.path.join(CMP, "EB.woff2"),
     "OFL 1.1 · Google Fonts", "closest sibling: same Garamond bones, slightly softer serifs"),
    ("Baskervville", "F2", os.path.join(CMP, "Baskervville.woff2"),
     "OFL 1.1 · Google Fonts", "close: high contrast, heavier stress, wider"),
    ("Libre Caslon Display", "F3", os.path.join(CMP, "Libre.woff2"),
     "OFL 1.1 · Google Fonts", "close in spirit: Caslon display, sturdier, less delicate"),
    ("Playfair Display", "F4", os.path.join(CMP, "Playfair.woff2"),
     "OFL 1.1 · Google Fonts", "similar in spirit: more modern, sharp thin/thick"),
    ("Cardo", "F5", os.path.join(CMP, "Cardo.woff2"),
     "OFL 1.1 · Google Fonts", "similar: scholar's old-style, lower contrast, calmer"),
    ("Gilda Display", "F6", os.path.join(CMP, "Gilda.woff2"),
     "OFL 1.1 · Google Fonts", "similar in spirit: display serif, rounder, warmer"),
]

SCALE = 0.60
SLOT_W = int(CARD_W * SCALE)
SLOT_H = int(CARD_H * SCALE)
GAP = 30
PAD = 44
HEADER = 96
LABEL_H = 96
COLS = 4
ROWS = 2
SHEET_W = PAD * 2 + COLS * SLOT_W + (COLS - 1) * GAP
SHEET_H = HEADER + ROWS * (SLOT_H * 2 + 18 + LABEL_H) + PAD


def face_css():
    out = []
    for i, (_, fam, path, _, _) in enumerate(FONTS):
        out.append("@font-face{font-family:'%s';src:url(data:font/woff2;base64,%s) format('woff2');}"
                   % (fam, b64(path)))
    return "".join(out)


def card(fam, word, paper_b64):
    return f"""<div class="slot"><div class="card" style="background-image:url(data:image/png;base64,{paper_b64})">
  <div class="glow"></div><div class="vign"></div>
  <div class="rule top"></div><div class="rule bot"></div>
  <div class="dot" style="left:11.2%;top:132px"></div>
  <div class="dot" style="left:88.8%;top:132px"></div>
  <div class="dot" style="left:11.2%;top:322px"></div>
  <div class="dot" style="left:88.8%;top:322px"></div>
  <div class="dot mid" style="left:50%;top:322px"></div>
  <div class="word" data-font="{fam}">{word}</div>
</div></div>"""


def build_html(paper_b64):
    cells = []
    for label, fam, path, lic, verdict in FONTS:
        cells.append(f"""<div class="cell">
  <div class="cards">{card(fam, 'BAKER', paper_b64)}{card(fam, 'SAXOPHONE', paper_b64)}</div>
  <div class="fname">{label}</div>
  <div class="lic">{lic}</div>
  <div class="verdict">{verdict}</div>
</div>""")
    clip = deckle()
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
{face_css()}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{SHEET_W}px;height:{SHEET_H}px;background:#26221d}}
.sheet{{width:{SHEET_W}px;height:{SHEET_H}px;padding:{PAD}px}}
.head{{font-family:'F1',sans-serif;color:#cfc6b4;font-size:20px;letter-spacing:.05em;margin-bottom:18px}}
.head b{{color:#f3ead8;font-weight:400}}
.head span{{color:#8d8474;font-size:16px;margin-left:12px}}
.grid{{display:grid;grid-template-columns:repeat({COLS},{SLOT_W}px);gap:{GAP}px}}
.cell{{width:{SLOT_W}px}}
.cards{{display:flex;flex-direction:column;gap:18px;margin-bottom:14px}}
.slot{{width:{SLOT_W}px;height:{SLOT_H}px;position:relative}}
.card{{position:absolute;top:0;left:0;width:{CARD_W}px;height:{CARD_H}px;transform:scale({SCALE});transform-origin:top left;
  background-size:cover;background-position:center;clip-path:{clip};
  filter:drop-shadow(0 8px 16px rgba(0,0,0,.45)) drop-shadow(0 0 12px rgba(0,0,0,.35))}}
.glow{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 48%, rgba(255,250,236,.26) 0%, rgba(255,250,236,0) 62%)}}
.vign{{position:absolute;inset:0;box-shadow:inset 0 0 44px rgba(118,88,52,.16), inset 0 0 2px rgba(90,66,38,.30)}}
.rule{{position:absolute;left:50%;transform:translateX(-50%);height:0;border-top:1.4px solid #6b5334}}
.rule.top{{top:132px;width:520px}}
.rule.bot{{top:322px;width:520px}}
.dot{{position:absolute;width:5px;height:5px;border-radius:50%;background:#6b5334;transform:translate(-50%,-50%)}}
.dot.mid{{opacity:.75;width:4px;height:4px}}
.word{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);font-weight:700;font-size:104px;
  letter-spacing:.12em;color:#2b2119;white-space:nowrap;text-indent:.12em}}
.fname{{font-family:'F1',sans-serif;color:#f0e7d5;font-size:19px}}
.lic{{font-family:'F1',sans-serif;color:#8d8474;font-size:14px;margin-top:3px}}
.verdict{{font-family:'F1',sans-serif;color:#bfae8e;font-size:15px;margin-top:6px;line-height:1.25}}
</style></head><body>
<div class="sheet">
  <div class="head"><b>BAKER / SAXOPHONE on the H1 card</b> — six fonts next to Cormorant Garamond
    <span>same card, same rules, same paper; only the font changes</span></div>
  <div class="grid">{''.join(cells)}</div>
</div>
<script>
  // auto-fit each word to the card the way the H1 column does
  document.querySelectorAll('.word').forEach(function(w){{
    w.style.fontFamily = "'" + w.dataset.font + "', serif";
    var max = {CARD_W} * 0.82;
    w.style.fontSize = '104px';
    var natural = w.offsetWidth;
    if (natural > max) {{ w.style.fontSize = Math.floor(104 * max / natural) + 'px'; }}
  }});
</script>
</body></html>"""


def main():
    paper = find_paper("cold-press-paper-texture")
    html = build_html(b64(paper))
    tmp = "/tmp/_font_sheet.html"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(html)
    out = "/downloads/ninocod-font-sheet.png"
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        pg = b.new_page(viewport={"width": SHEET_W, "height": SHEET_H}, device_scale_factor=2)
        pg.goto("file://" + tmp)
        pg.wait_for_timeout(1200)
        pg.screenshot(path=out)
        b.close()
    print("wrote", out, SHEET_W, SHEET_H)


if __name__ == "__main__":
    main()
