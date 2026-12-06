# the original paper card from paperSym.py, WITHOUT the symbol: card_i + softlight(.9) only
import numpy as np
from PIL import Image, ImageFilter
s = open("sat.py").read().split('ssheet("#d2b88a"')[0]; exec(s)
rng = np.random.default_rng(11)
w, h = CW, CH
def noise(sc):
    n = rng.standard_normal((h // sc + 3, w // sc + 3)).astype("float32")
    return np.asarray(Image.fromarray(n).resize((w, h), Image.BICUBIC))
bump = noise(2) * .6 + noise(4) * .9 + noise(9) * .8 + noise(22) * .5
b8 = ((bump - bump.min()) / (bump.max() - bump.min()) * 255).astype("uint8")
bump = np.asarray(Image.fromarray(b8).filter(ImageFilter.GaussianBlur(.8))).astype("float32")
gy, gx = np.gradient(bump); l = -gx - gy; l /= l.std()
G = np.clip(128 + l * 34 + noise(2) * 3, 0, 255).astype("uint8")
np.save("G.npy", G)
def softlight(img, amt=1.0):
    a = np.asarray(img).astype("float32"); c = a[..., :3] / 255; g = G[..., None] / 255
    out = np.where(g < .5, c - (1 - 2 * g) * c * (1 - c), c + (2 * g - 1) * (np.sqrt(c) - c))
    out = c + (out - c) * amt
    return Image.fromarray(np.dstack([np.clip(out * 255, 0, 255), a[..., 3]]).astype("uint8"), "RGBA")
from playwright.sync_api import sync_playwright
svg = card_i("red", 3, "#f0e6cf", 'light')
svg = svg.replace('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d"' % (W, H),
                  '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d"' % (CW, CH), 1)
svg = svg.replace('viewBox="0 0 %d %d"' % (W, H), 'viewBox="0 0 %d %d"' % (W, H), 1)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": CW, "height": CH}, device_scale_factor=1)
    pg.set_content('<body style="margin:0;background:transparent">%s</body>' % svg); pg.wait_for_timeout(200)
    import io
    im = Image.open(io.BytesIO(pg.screenshot(omit_background=True))).convert("RGBA"); b.close()
print("raw", im.size)
im = softlight(im, .9)
im.save("orig-paper-red.png")
print("saved", im.size)
