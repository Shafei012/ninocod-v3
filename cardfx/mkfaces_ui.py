# card faces for ui-v2: card_i() from sat.py (the approved card), rendered once per colour/seed at the
# game ratio 680x435 with the exact recipe of the approved empty card (cardfx/card_empty_435.py).
# No bottom strip: the kraft band was deleted (Telegram 66441205, 2026-12-06).
# The material is card_i()'s. Two corrections, both measured off the sheet and nothing else: the dark
# frame->field edge ring is removed, and the cream frame is lifted to the sheet's 240,229,206.
# No paper bump, no softlight, no colour shift on the field.
import io, os, re
from playwright.sync_api import sync_playwright
import numpy as np
from PIL import Image

src = open("sat.py").read().split('ssheet("#d2b88a"')[0]
exec(src)

OUT = "/downloads/ninocod-v3/ui-v2/themes/engraver/cards"
# the sheet's red field (Telegram 66487582): 154,62,63 instead of the token's 123,31,39, game card art only
FILL = dict(FILL); FILL["red"] = (154, 62, 63)
TW, TH = 680, 435
COLOURS = ["red", "blue", "black", "cream"]
SEEDS = [3, 8, 13, 18, 23, 28]


# the sheet's card has no dark line between the cream frame and the field (06:24 brief, symbol face):
# card_i()'s `edge` ring (fill #17120f) is stripped here, exactly as the word face does in game.js.
EDGE = re.compile(r'<path d="[^"]*" fill="#17120f" fill-rule="evenodd"/>')


# the sheet's frame is 240,229,206; card_i()'s `pp` paper grain lands it at 233,223,199. Lift the
# cream frame to the sheet value so the symbol face and the word face (--rv-frame #f0e6cf) agree.
FRAME_GAIN = (240 / 233, 229 / 223, 206 / 199)


def sheet_frame(im):
    a = np.asarray(im).astype(np.float32)
    m = (a[..., 3] > 200) & (a[..., 0] > 190) & (a[..., 1] > 185) & (a[..., 2] > 165)
    for ch, g in enumerate(FRAME_GAIN):
        a[..., ch][m] = np.clip(a[..., ch][m] * g, 0, 255)
    return Image.fromarray(a.astype("uint8"), "RGBA")


def render(svg):
    svg = EDGE.sub("", svg)
    html = (f'<body style="margin:0;background:transparent">'
            f'<div style="transform:scale(2);transform-origin:0 0;width:{W}px;height:{H}px">{svg}</div></body>')
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": TW, "height": TH}, device_scale_factor=1)
        pg.set_content(html)
        pg.wait_for_timeout(220)
        img = Image.open(io.BytesIO(pg.screenshot(omit_background=True))).convert("RGBA")
        b.close()
    return sheet_frame(img)


def main():
    global W, H
    W, H = 340, 217.5
    tot = 0
    for c in COLOURS:
        for k, sd in enumerate(SEEDS):
            im = render(card_i(c, sd, "#f0e6cf", "light"))
            f = f"{OUT}/face-{c}-{k}.webp"
            im.save(f, "WEBP", quality=95, method=6)
            tot += os.path.getsize(f)
    print("files:", len(COLOURS) * len(SEEDS), "total KB:", tot // 1024)
    print(Image.open(f"{OUT}/face-red-0.webp").size)


if __name__ == "__main__":
    main()
