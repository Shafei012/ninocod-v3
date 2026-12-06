# word-card paper, one per field colour: card_i()'s own field + paper bump + the approved weathering,
# rendered at the game ratio 680x435 (100x64) with the exact recipe of the approved empty card
# (cardfx/card_empty_435.py: card_i(colour, 18, "#f0e6cf", "light"), no extra pass of mine).
# Cropped inside the frame because the word face draws its own wavy frame in SVG.
# No bottom strip: the kraft band was deleted (Telegram 66441205, 2026-12-06).
import io
import numpy as np
from playwright.sync_api import sync_playwright
from PIL import Image

src = open("sat.py").read().split('ssheet("#d2b88a"')[0]
exec(src)

OUT = "/downloads/ninocod-v3/ui-v2/themes/engraver/cards"
# the sheet's paper (H1 column, Telegram 66464356): card_i()'s cream field warmed to 239,222,190
# from its own 231,220,192. A gain on the paper only - the frame is drawn by the SVG, not this asset.
GAIN = (239 / 231, 222 / 220, 190 / 192)
# the red field is the sheet's red (Mohamed's markup on the H1 column, Telegram 66487582): the sheet reads
# 154,62,63 and the approved token #7b1f27 reads 123,31,39. Scoped to the game's card art, not to cbase.py.
# Pre-divided by GAIN so the rendered field lands on 154,62,63.
FILL = dict(FILL); FILL["red"] = (149, 61, 64)
TW, TH = 680, 435                 # the approved card ratio
SEED = 3 + 5 * 3                  # the cream column of the colour-subtle row, same as the empty card
COLOURS = [("cream", "paper-cream"), ("red", "paper-red"), ("blue", "paper-blue"), ("black", "paper-black")]


def render(svg):
    html = (f'<body style="margin:0;background:transparent">'
            f'<div style="transform:scale(2);transform-origin:0 0;width:{W}px;height:{H}px">{svg}</div></body>')
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": TW, "height": TH}, device_scale_factor=1)
        pg.set_content(html)
        pg.wait_for_timeout(250)
        img = Image.open(io.BytesIO(pg.screenshot(omit_background=True))).convert("RGBA")
        b.close()
    return img


def main():
    global W, H
    W, H = 340, 217.5
    for colour, name in COLOURS:
        im = render(card_i(colour, SEED, "#f0e6cf", "light"))
        w2, h2 = im.size
        box = (int(w2 * 0.048), int(h2 * 0.045), int(w2 * 0.952), int(h2 * 0.955))
        inner = im.crop(box).resize((w2, h2), Image.LANCZOS)
        a = np.asarray(inner).astype(np.float32)
        for ch in range(3):
            a[..., ch] *= GAIN[ch]
        inner = Image.fromarray(np.clip(a, 0, 255).astype("uint8"), "RGBA")
        inner.save(f"{OUT}/{name}.webp", "WEBP", quality=95, method=6)
        print("wrote", name, inner.size)


if __name__ == "__main__":
    main()
