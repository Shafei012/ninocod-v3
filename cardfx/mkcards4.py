#!/usr/bin/env python3
"""Row-4 card strip: the colour-field symbol face, through the wordCards6 pipeline.

Same page, same card() / wavyRect / parchment paper as the H1 sheet; only the field colour and the
Muse ink change. Fields are the game's own palette (ui-v2/game.js CARD_CFG). Card output ratio is the
game's 100x64 -> 680x435. Inks: /downloads/ninocod-v3-muse/ink (the Muse set he picked from).
"""
import os
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HTML = os.path.abspath("wordCards6.html")
INK = "/downloads/ninocod-v3-muse/ink"
OUT = "/downloads/ninocod-cards4-row4.png"
W, H = 680, 435
K = 4.0

CARDS = [
    ("red",     "#7b1f27", "watch",     "red . pocket watch",  "on-dark"),
    ("blue",    "#34506f", "key",       "blue . key",          "on-dark"),
    ("black",   "#141416", "raven",     "black . raven",       "on-dark"),
    ("neutral", "#e8dcc0", "hourglass", "neutral . hourglass", "on-light"),
]


def render():
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1400, "height": 900}, device_scale_factor=K)
        pg.goto("file://" + HTML)
        pg.wait_for_timeout(1500)
        pg.evaluate("""(cards) => {
            document.body.innerHTML = '';
            document.body.style.background = 'transparent';
            const wrap = document.createElement('div');
            wrap.id = 'wrap';
            wrap.style.cssText = 'position:absolute;left:0;top:0;display:flex;gap:24px';
            const st = document.createElement('style');
            st.textContent = '.c.sym img{width:64%;height:64%}'
              + '.c.sym img.on-dark{filter:sepia(.26) saturate(1.22) contrast(1.06) drop-shadow(1.6px 2.4px 2px rgba(0,0,0,.55))}'
              + '.c.sym img.on-light{filter:sepia(.42) saturate(1.3) brightness(.52) contrast(1.18) drop-shadow(1.4px 2px 1.6px rgba(0,0,0,.45))}';
            document.head.appendChild(st);
            cards.forEach((c, i) => {
                const d = document.createElement('div');
                d.className = 'c sym';
                d.id = 'card' + i;
                d.innerHTML = card(i, c.field, "parchment", "c4_" + i, () => "")
                            + '<img class="' + c.tone + '" src="file://' + c.ink + '">';
                wrap.appendChild(d);
            });
            document.body.appendChild(wrap);
        }""", [{"field": f, "ink": f"{INK}/{ink}.webp", "tone": tone} for _, f, ink, _, tone in CARDS])
        pg.wait_for_timeout(700)
        outs = []
        for i in range(len(CARDS)):
            path = f"/tmp/c4_{i}.png"
            pg.query_selector(f"#card{i}").screenshot(path=path, omit_background=True)
            outs.append(path)
        b.close()
    return outs


def main():
    paths = render()
    cards = []
    for p in paths:
        im = Image.open(p).convert("RGBA")
        cards.append(im.resize((W, H), Image.LANCZOS))
    cards[0].save("/downloads/ninocod-card-row4-red.png")

    pad, gap, cap = 40, 26, 62
    sw = pad * 2 + W * len(cards) + gap * (len(cards) - 1)
    sh = pad + 34 + H + cap
    out = Image.new("RGB", (sw, sh), (38, 34, 29))
    d = ImageDraw.Draw(out)
    def font(sz, bold=False):
        try:
            return ImageFont.truetype("/downloads/ninocod-v3/fonts/inter-latin-400-normal.woff2", sz)
        except Exception:
            return ImageFont.load_default()
    f_title, f_lab = font(26), font(22)
    d.text((pad, pad - 6), "row 4 . colour field + element . colour subtle + shadow . 680x435", fill=(232, 223, 204), font=f_title)
    top = pad + 34
    for i, im in enumerate(cards):
        x = pad + i * (W + gap)
        sil = Image.new("L", im.size, 0)
        sil.paste(im.split()[3], (0, 0))
        dark = Image.new("RGB", im.size, (12, 10, 8))
        out.paste(dark, (x, top + 2), sil.filter(ImageFilter.GaussianBlur(52)).point(lambda v: int(v * .55)))
        out.paste(dark, (x, top + 2), sil.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * .30)))
        out.paste(im.convert("RGB"), (x, top), im.split()[3])
        d.text((x + 4, top + H + 16), CARDS[i][3], fill=(226, 216, 197), font=f_lab)
    out.save(OUT)
    print("wrote", OUT, out.size)


if __name__ == "__main__":
    main()
