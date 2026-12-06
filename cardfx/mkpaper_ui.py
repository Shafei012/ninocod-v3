# word-card paper: card_i()'s own cream field + paper bump + the bottom strip, cropped inside the
# frame (the word face draws its own wavy frame in SVG). Replaces the app's parchment.webp photo.
import io, numpy as np
from PIL import Image
s = open("sat.py").read().split('ssheet("#d2b88a"')[0]; exec(s)
ns = {}; exec(open('layoutsJ.py').read().split('css=re.sub')[0], ns)
strip = ns['strip']; V = ns['V']
STRIP = strip(312, 58, **V[3][5]).replace(
    '<svg viewBox="0 0 312 58" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:100%;display:block;overflow:visible">',
    '<svg x="27.4" y="146" width="285.2" height="58" viewBox="0 0 312 58" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg" overflow="visible">', 1)
# paper bump exactly as paperSym.py
rng = np.random.default_rng(11); w, h = CW, CH
def noise(sc):
    n = rng.standard_normal((h//sc+3, w//sc+3)).astype("float32")
    return np.asarray(Image.fromarray(n).resize((w, h), Image.BICUBIC))
bump = noise(2)*.6 + noise(4)*.9 + noise(9)*.8 + noise(22)*.5
b8 = ((bump-bump.min())/(bump.max()-bump.min())*255).astype("uint8")
bump = np.asarray(Image.fromarray(b8).filter(ImageFilter.GaussianBlur(.8))).astype("float32")
gy, gx = np.gradient(bump); l = -gx-gy; l /= l.std()
G = np.clip(128+l*34+noise(2)*3, 0, 255).astype("uint8")
def softlight(img, amt=1.0):
    a = np.asarray(img).astype("float32"); c = a[..., :3]/255; g = G[..., None]/255
    out = np.where(g < .5, c-(1-2*g)*c*(1-c), c+(2*g-1)*(np.sqrt(c)-c))
    return Image.fromarray(np.dstack([np.clip((c+(out-c)*amt)*255, 0, 255), a[..., 3]]).astype("uint8"), "RGBA")
from playwright.sync_api import sync_playwright
svg = card_i("cream", 3, "#f0e6cf", 'light').replace("</svg>", STRIP+"</svg>", 1)
svg = svg.replace('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d"' % (W, H),
                  '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d"' % (CW, CH), 1)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": CW, "height": CH}, device_scale_factor=1)
    pg.set_content('<body style="margin:0;background:transparent">%s</body>' % svg); pg.wait_for_timeout(200)
    im = Image.open(io.BytesIO(pg.screenshot(omit_background=True))).convert("RGBA"); b.close()
im = softlight(im, .9)
# crop inside the drawn frame, keep the strip, then stretch back to the card size
W2, H2 = im.size
box = (int(W2*0.048), int(H2*0.045), int(W2*0.952), int(H2*0.955))
inner = im.crop(box).resize((W2, H2), Image.LANCZOS)
out = "/downloads/ninocod-v3/ui-v2/themes/engraver/cards/paper-cream.webp"
inner.save(out, "WEBP", quality=92, method=6)
print("saved", out, inner.size)
