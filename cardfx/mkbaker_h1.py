#!/usr/bin/env python3
"""Render the BAKER word card through the exact pipeline that produced the H1/H2/H3 sheet.

The sheet is cardfx/wordCards6.html screenshotted by cardfx/wordCards6.py. This script loads the
same file, reuses its own card() / HAIR / CREAM / parchment paper, drops one H1 (f1) word card on
the page, and screenshots that element at 680px wide. No numbers are re-derived.
"""
import os
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HTML = os.path.abspath("wordCards6.html")
CARD = "/downloads/ninocod-baker-h1.png"
SIDE = "/downloads/ninocod-h1-vs-ours.png"
SHEET = "/downloads/image-c2119a25.jpg"
BOX = (52, 575, 460, 836)          # H1 BAKER card in the sheet, tight crop
CW, CH = 212, 136                  # .c in wordCards6.html
OUT_W, OUT_H = 680, 435            # the game card is a 100x64 viewBox -> 680x435
K = 4.0                            # render 4x, then downscale to OUT

def render():
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1000, "height": 1000}, device_scale_factor=K)
        pg.goto("file://" + HTML)
        pg.wait_for_timeout(1500)
        fonts = pg.evaluate("""() => ({
            cormorant: document.fonts.check("700 25px 'Cormorant Garamond'"),
            naskh: document.fonts.check("700 21px 'Noto Naskh Arabic'"),
            loaded: [...document.fonts].map(f => f.family + ' ' + f.weight).slice(0, 12)
        })""")
        pg.evaluate("""() => {
            document.body.innerHTML = '';
            document.body.style.background = 'transparent';
            const wrap = document.createElement('div');
            wrap.id = 'wrap';
            wrap.style.cssText = 'position:absolute;left:0;top:0;background:transparent';
            wrap.innerHTML = '<div class="c f1" id="one">' + card(0, CREAM, "parchment", "one1", HAIR)
                           + '<div class="cw">BAKER</div></div>';
            document.body.appendChild(wrap);
        }""")
        pg.wait_for_timeout(500)
        pg.query_selector("#one").screenshot(path=CARD, omit_background=True)
        b.close()
    return fonts

def tight(im):
    """crop to the card itself (ground is ~#26221d, the card is far brighter)."""
    import numpy as np
    a = np.asarray(im.convert("RGB")).astype(int)
    lum = a.sum(axis=2) / 3.0
    ys, xs = np.where(lum > 80)
    return im.crop((int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1))


def tight_alpha(im):
    """crop the render to the drawn card (the element box keeps a small transparent margin)."""
    import numpy as np
    a = np.asarray(im.split()[3])
    ys, xs = np.where(a > 200)   # the card itself, not the drop shadow
    return im.crop((int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1))


def measure(im, label):
    import numpy as np
    a = np.asarray(im.convert("RGB")).astype(int)
    h, w, _ = a.shape
    lum = a.sum(axis=2) / 3.0
    interior = np.zeros((h, w), bool)
    interior[18:h - 18, 18:w - 18] = True
    y0, y1 = int(h * .40), int(h * .60)
    band = (lum < 120)[y0:y1] & interior[y0:y1]
    wy, wx = np.where(band)
    print(f"{label:6s} card={w}x{h} word_h={int(wy.max()-wy.min()+1)}px "
          f"word_w={round((wx.max()-wx.min()+1)/w*100,1)}% "
          f"word_cy={round((wy.mean()+y0)/h*100,1)}%")
    rows = ((lum < 196) & interior).sum(axis=1)
    rr = [y for y in range(h) if rows[y] > w * .40]
    groups, cur = [], None
    for y in rr:
        if cur and y - cur[-1] <= 2:
            cur.append(y)
        else:
            if cur: groups.append(cur)
            cur = [y]
    if cur: groups.append(cur)
    groups = [g for g in groups if len(g) <= 8]
    if len(groups) >= 2:
        ty, by = int(np.mean(groups[0])), int(np.mean(groups[-1]))
        xs_r = np.where((lum < 196)[ty] & interior[ty])[0]
        runs, cur = [], [xs_r[0]]
        for xv in xs_r[1:]:
            if xv - cur[-1] <= 3: cur.append(xv)
            else: runs.append(cur); cur = [xv]
        runs.append(cur)
        cur = max(runs, key=len)
        print(f"{label:6s} rule_top={round(ty/h*100,1)}% rule_bot={round(by/h*100,1)}% "
              f"rule_len={round(len(cur)/w*100,1)}% rule_colour={[int(a[ty, int(np.median(cur)), i]) for i in range(3)]}")


def ground(card, pad=30):
    w, h = card.size
    out = Image.new("RGB", (w + pad * 2, h + pad * 2), (38, 34, 29))
    if card.mode != "RGBA":
        card = card.convert("RGBA")
    sil = Image.new("L", card.size, 0)
    sil.paste(card.split()[3], (0, 0))
    dark = Image.new("RGB", card.size, (12, 10, 8))
    out.paste(dark, (pad, pad + 2), sil.filter(ImageFilter.GaussianBlur(52)).point(lambda v: int(v * .55)))
    out.paste(dark, (pad, pad + 2), sil.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * .30)))
    out.paste(card.convert("RGB"), (pad, pad), card.split()[3])
    return out

def main():
    fonts = render()
    print("fonts:", fonts["cormorant"], fonts["naskh"])
    card = Image.open(CARD).convert("RGBA")
    print("render:", card.size, "-> output:", (OUT_W, OUT_H))
    card = card.resize((OUT_W, OUT_H), Image.LANCZOS)
    card.save(CARD)
    h1 = tight(Image.open(SHEET).crop(BOX)).convert("RGB")
    print("h1 tight:", h1.size)
    h1 = h1.resize(card.size, Image.LANCZOS)
    ours = tight_alpha(card)
    print("ours tight:", ours.size)
    measure(h1, "H1")
    measure(ours, "ours")
    ours_rgb = card.convert("RGB")
    import numpy as np
    alpha = np.asarray(card.split()[3]) > 200
    a = np.asarray(ours_rgb).astype(int)
    px = a[alpha]
    print("ours  mean", [int(px[:, i].mean()) for i in range(3)],
          "sd", round(float((px.sum(axis=1) / 3).std()), 2))
    a = np.asarray(h1).astype(int)
    px = a.reshape(-1, 3)
    print("H1    mean", [int(px[:, i].mean()) for i in range(3)],
          "sd", round(float((px.sum(axis=1) / 3).std()), 2))
    # side by side, both at the card's own size
    g1, g2 = ground(h1), ground(ours)
    gw, gh = g1.size
    gap, cap = 26, 46
    out = Image.new("RGB", (gw * 2 + gap, gh + cap), (38, 34, 29))
    d = ImageDraw.Draw(out)
    try:
        f = ImageFont.truetype("/downloads/ninocod-v3/ui-v2/fonts/inter-latin-400-normal.woff2", 24)
    except Exception:
        f = ImageFont.load_default()
    out.paste(g1, (0, 0))
    out.paste(g2, (gw + gap, 0))
    d.text((20, gh + 12), "H1 (crop of the sheet)", fill=(232, 223, 204), font=f)
    d.text((gw + gap + 20, gh + 12), "ours (wordCards6 pipeline)", fill=(232, 223, 204), font=f)
    out.save(SIDE)
    print("wrote", SIDE, out.size)

if __name__ == "__main__":
    main()
