# card faces for ui-v2: card_i() from sat.py (the approved card) + the paperSym.py bottom strip,
# rendered once per colour/seed. Nothing here is a number of mine: the geometry, the frame,
# the field, the strip and the paper all come from cardfx.
import io, os, re, json
import numpy as np
from PIL import Image

s = open("sat.py").read().split('ssheet("#d2b88a"')[0]
exec(s)

ns = {}
exec(open('layoutsJ.py').read().split('css=re.sub')[0], ns)
strip = ns['strip']; V = ns['V']
STRIP = strip(312, 58, **V[3][5])
# nested <svg> at the paperSym position (8.06% / 63.48% of the card, 83.87% x 25.22%)
STRIP = STRIP.replace(
    '<svg viewBox="0 0 312 58" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:100%;display:block;overflow:visible">',
    '<svg x="27.4" y="146" width="285.2" height="58" viewBox="0 0 312 58" preserveAspectRatio="none" '
    'xmlns="http://www.w3.org/2000/svg" overflow="visible">', 1)
assert 'x="27.4"' in STRIP, "strip rewrite failed"

OUT = "/downloads/ninocod-v3/ui-v2/themes/engraver/cards"
os.makedirs(OUT, exist_ok=True)
COLOURS = ["red", "blue", "black", "cream"]
SEEDS = [3, 8, 13, 18, 23, 28]
M = 0                       # card_i draws the card inside the viewBox; no margin
VW, VH = W + 2 * M, H + 2 * M
RS = 2                              # asset at paperSym's own resolution (680x460 for the 340x230 card)

jobs = []
for c in COLOURS:
    for k, sd in enumerate(SEEDS):
        svg = card_i(c, sd, "#f0e6cf", 'light').replace("</svg>", STRIP + "</svg>", 1)
        svg = svg.replace('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d"' % (W, H),
                          '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d"' % (VW*RS, VH*RS), 1)
        # shift the card into the margin
        svg = svg.replace('viewBox="0 0 %d %d"' % (W, H),
                          'viewBox="%d %d %d %d"' % (-M, -M, VW, VH), 1)
        jobs.append((c, k, svg))

# ---- paper bump: the softlight pass from paperSym.py (its own noise, not mine) ----
rng = np.random.default_rng(11)
pw, ph = VW * 2, VH * 2   # paperSym computes its bump at 2x the card
def noise(sc):
    n = rng.standard_normal((ph // sc + 3, pw // sc + 3)).astype("float32")
    return np.asarray(Image.fromarray(n).resize((pw, ph), Image.BICUBIC))
bump = noise(2) * .6 + noise(4) * .9 + noise(9) * .8 + noise(22) * .5
b8 = ((bump - bump.min()) / (bump.max() - bump.min()) * 255).astype("uint8")
bump = np.asarray(Image.fromarray(b8).filter(ImageFilter.GaussianBlur(.8))).astype("float32")
gy, gx = np.gradient(bump)
l = -gx - gy
l /= l.std()
G = np.clip(128 + l * 34 + noise(2) * 3, 0, 255).astype("uint8")
G = np.asarray(Image.fromarray(G).resize((VW*RS, VH*RS), Image.BICUBIC))

def softlight(img, amt=1.0):
    a = np.asarray(img).astype("float32")
    c = a[..., :3] / 255
    g = G[..., None] / 255 * 1.0
    out = np.where(g < .5, c - (1 - 2 * g) * c * (1 - c), c + (2 * g - 1) * (np.sqrt(c) - c))
    out = c + (out - c) * amt
    return Image.fromarray(np.dstack([np.clip(out * 255, 0, 255), a[..., 3]]).astype("uint8"), "RGBA")

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": VW*RS, "height": VH*RS}, device_scale_factor=1)
    for c, k, svg in jobs:
        pg.set_content('<body style="margin:0;background:transparent">%s</body>' % svg)
        pg.wait_for_timeout(160)
        im = Image.open(io.BytesIO(pg.screenshot(omit_background=True))).convert("RGBA")
        im = softlight(im, .9)
        im.save(f"{OUT}/face-{c}-{k}.webp", "WEBP", quality=92, method=6)
    b.close()

tot = 0
for c in COLOURS:
    for k in range(len(SEEDS)):
        f = f"{OUT}/face-{c}-{k}.webp"
        tot += os.path.getsize(f)
print("files:", len(jobs), "total KB:", tot // 1024)
print(Image.open(f"{OUT}/face-red-0.webp").size)
