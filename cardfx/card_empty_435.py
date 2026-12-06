#!/usr/bin/env python3
"""The approved empty card, at the game ratio 680x435.

Same card_i("cream", seed, "#f0e6cf", "light") art as the colour-subtle row in sat.py - only the
height changes (340x217.5 units instead of 340x230), so every other number stays as it was.
"""
import io
from playwright.sync_api import sync_playwright
from PIL import Image

src = open("sat.py").read().split('ssheet("#d2b88a"')[0]
exec(src)

OUT = "/downloads/ninocod-v3/cardfx/assets/card-face-empty.png"
WEBP = "/downloads/ninocod-v3/ui-v2/themes/engraver/cards/card-face-empty.webp"
TW, TH = 680, 435


def main():
    global W, H
    W, H = 340, 217.5                      # 100:64 card, halved for the 2x render
    svg = card_i("cream", 3 + 5 * 3, "#f0e6cf", "light")
    html = (f'<body style="margin:0;background:transparent">'
            f'<div style="transform:scale(2);transform-origin:0 0;width:{W}px;height:{H}px">{svg}</div></body>')
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": TW, "height": TH}, device_scale_factor=1)
        pg.set_content(html)
        pg.wait_for_timeout(300)
        img = Image.open(io.BytesIO(pg.screenshot(omit_background=True))).convert("RGBA")
        b.close()
    print("render", img.size)
    img.save(OUT)
    img.save(WEBP, "WEBP", quality=95, method=6)
    print("wrote", OUT, WEBP)


if __name__ == "__main__":
    main()
