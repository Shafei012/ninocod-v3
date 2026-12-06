#!/usr/bin/env python3
"""Bake the card weathering - grain, creases, dots - into transparent assets.

The layer is drawn once by card_i(..., only_marks=True) at the card's output size (680x435, the game's
100x64 ratio) and saved as assets/card-weathering-{light,dark}.png:
  light - dark ink, for the cream field
  dark  - light ink, for the red / blue / black fields
card_i() then composites the matching one instead of drawing it, so the sheet scripts and the card
asset read the same file. Both are baked from the approved cream card's seed (18).
"""
import io
from playwright.sync_api import sync_playwright
from PIL import Image

src = open("sat.py").read().split('ssheet("#d2b88a"')[0]
exec(src)

OUT = "assets"
TW, TH = 680, 435
SEED = 3 + 5 * 3          # the cream column of the colour-subtle row


def render(svg):
    html = (f'<body style="margin:0;background:transparent">'
            f'<div style="transform:scale(2);transform-origin:0 0;width:{W}px;height:{H}px">{svg}</div></body>')
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": TW, "height": TH}, device_scale_factor=1)
        pg.set_content(html)
        pg.wait_for_timeout(300)
        img = Image.open(io.BytesIO(pg.screenshot(omit_background=True))).convert("RGBA")
        b.close()
    return img


def main():
    global W, H
    W, H = 340, 217.5
    for tone, field in (("light", "cream"), ("dark", "red")):
        img = render(card_i(field, SEED, "#f0e6cf", "light", marks="code", only_marks=True))
        path = f"{OUT}/card-weathering-{tone}.png"
        img.save(path)
        print(path, img.size)


if __name__ == "__main__":
    main()
