# spy card sheet: the approved cardfx symbol card (paperSym_big recipe: thick cream frame,
# red field, bottom strip, clean paper) with every symbol of the app's spy set, one per card.
# source: card_i() from sat.py (the sheet Mohamed approved) + the app's approved symbol art
# (ui-v2/themes/engraver/symbols/*.webp). nothing from the ui-v2 runtime render.
import re, urllib.parse as _u, json
s = open("sat.py").read().split('ssheet("#d2b88a"')[0]
exec(s)

SYMDIR = "/downloads/ninocod-v3/ui-v2/themes/engraver/symbols/"
NAMES = ["watch", "compass", "key", "magnifier", "hourglass", "raven",
         "book", "bottle", "box", "candle", "coin", "dividers",
         "envelope", "feather", "gem", "glasses", "inkwell", "lighter",
         "locket", "map", "pen", "satchel", "scroll", "spyglass"]

rng = np.random.default_rng(11)
w, h = CW, CH
def noise(sc):
    n = rng.standard_normal((h // sc + 3, w // sc + 3)).astype("float32")
    return np.asarray(Image.fromarray(n).resize((w, h), Image.BICUBIC))
bump = noise(2) * .6 + noise(4) * .9 + noise(9) * .8 + noise(22) * .5
b8 = ((bump - bump.min()) / (bump.max() - bump.min()) * 255).astype("uint8")
bump = np.asarray(Image.fromarray(b8).filter(ImageFilter.GaussianBlur(.8))).astype("float32")
gy, gx = np.gradient(bump)
l = -gx - gy
l /= l.std()
G = np.clip(128 + l * 34 + noise(2) * 3, 0, 255).astype("uint8")

def softlight(img, amt=1.0):
    a = np.asarray(img).astype("float32")
    c = a[..., :3] / 255
    g = G[..., None] / 255 * 1.0
    out = np.where(g < .5, c - (1 - 2 * g) * c * (1 - c), c + (2 * g - 1) * (np.sqrt(c) - c))
    out = c + (out - c) * amt
    return Image.fromarray(np.dstack([np.clip(out * 255, 0, 255), a[..., 3]]).astype("uint8"), "RGBA")

cards = render_svgs([card_i("red", 3 + 5 * i, "#f0e6cf", 'light') for i in range(len(NAMES))])

BOX = (int(CW * .15), int(CH * .095), int(CW * .85), int(CH * .615))
out = {}
for i, n in enumerate(NAMES):
    card = softlight(cards[i].copy(), .9)
    o = Image.open(SYMDIR + n + ".webp").convert("RGBA")
    layer = Image.new("RGBA", card.size, (0, 0, 0, 0))
    put2(layer, o, BOX, True)
    card.alpha_composite(layer)
    p = f"/tmp/spycard_{n}.png"
    card.save(p)
    out[n] = p
print("cards:", len(out))

# ---- strip (the approved bottom band from paperSym.py) ----
ns = {}
exec(open('layoutsJ.py').read().split('css=re.sub')[0], ns)
strip = ns['strip']; V = ns['V']
sx, sy, sw, sh_ = 30, 146, 312, 58
STRIP = strip(sw, sh_, **V[3][5])
m = re.sub(r'<filter.*?</filter>', '', STRIP, flags=re.S)
m = re.sub(r'filter="[^"]*"', '', m)
m = m.replace('style="width:100%;height:100%;display:block;overflow:visible"', 'width="312" height="58"')
mk = f"-webkit-mask-image:url('data:image/svg+xml;utf8,{_u.quote(m)}');-webkit-mask-size:100% 100%"
pc = lambda a, b, c, d: f'left:{a/372*100:.2f}%;top:{b/230*100:.2f}%;width:{c/372*100:.2f}%;height:{d/230*100:.2f}%'

CARDW = 340
cells = []
for n in NAMES:
    cells.append(
        f'<div class="cell"><div class="card" style="background-image:url(file://{out[n]})">'
        f'<div style="position:absolute;{pc(sx,sy,sw,sh_)}">{STRIP}'
        f'<div style="position:absolute;inset:0;background:url(file:///downloads/ninocod-v3/cardfx/pmapS.png) 0 0/100% 100%;mix-blend-mode:soft-light;{mk}"></div>'
        f'</div></div><div class="lab">{n}</div></div>')

HTML = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Corm;src:url('file:///downloads/ninocod-v3/ui-v2/themes/engraver/fonts/cormorant-latin-700.woff2') format('woff2')}}
*{{box-sizing:border-box}} body{{margin:0;background:#0e1118;padding:26px;font-family:Corm,serif}}
.grid{{display:grid;grid-template-columns:repeat(6,{CARDW}px);gap:26px 22px}}
.cell{{width:{CARDW}px}}
.card{{position:relative;width:{CARDW}px;aspect-ratio:372/230;background-size:100% 100%;filter:drop-shadow(0 3px 4px rgba(0,0,0,.5))}}
.lab{{margin-top:7px;text-align:center;color:#efe3c8;font-size:21px;letter-spacing:.04em}}
</style></head><body><div class="grid">{''.join(cells)}</div></body></html>'''
open("spySheet.html", "w").write(HTML)

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 6 * CARDW + 5 * 22 + 52, "height": 600}, device_scale_factor=2)
    pg.goto("file:///downloads/ninocod-v3/cardfx/spySheet.html")
    pg.wait_for_timeout(1500)
    pg.screenshot(path="/downloads/ninocod-spy-cards.png", full_page=True)
    b.close()
print("sheet saved")
