# card symbols in the original cardfx treatment (paperSym.py): build_obj() on the muse-etch art,
# colorize() with the sheet's red tint, then paper_sym(). Names with no muse-etch art fall back
# to the app's existing webp (only bottle, box, candle, feather).
# 01:39 mask fix: build_obj keeps the engraved cast shadow (a hatched block with a straight edge
# behind the object). clean() drops everything outside the object's filled ink silhouette, so the
# shadow block goes and the symbol keeps its own engraving.
import os
import numpy as np
import scipy.ndimage as ndi
from PIL import Image, ImageFilter
s = open("sat.py").read().split('ssheet("#d2b88a"')[0]
exec(s)

NAMES = ["watch", "compass", "key", "magnifier", "hourglass", "raven",
         "book", "bottle", "box", "candle", "coin", "dividers",
         "envelope", "feather", "gem", "glasses", "inkwell", "lighter",
         "locket", "map", "pen", "satchel", "scroll", "spyglass",
         "assassin-skull", "assassin-dagger", "assassin-vial",
         "assassin-snake", "assassin-scorpion", "assassin-thorns"]
SRC = "/downloads/ninocod-v3/ui-v2/themes/engraver/symbols/"
OUT = "/downloads/ninocod-v3/ui-v2/themes/engraver/cards"
RT = (214, 160, 70)          # elemSheetLight red tint

def paper_sym(o):
    a = np.asarray(o).astype("float32"); rgb = a[..., :3]
    paper = np.array([236, 224, 196], float)
    rgb = rgb * .78 + paper * .22 * (rgb.mean(axis=2, keepdims=True) / 255)
    return Image.fromarray(np.dstack([rgb, a[..., 3]]).astype("uint8"), "RGBA")

def build_clean(f):
    """build_obj() from sat.py + clean(): keep the object's own ink silhouette only."""
    g = np.asarray(Image.open(f"/downloads/muse-etch/{f}.png").convert("L").resize((1000, 1000), Image.LANCZOS)).astype(float)
    lab, n = ndi.label(g > 235)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    obj = ~np.isin(lab, list(edge)); obj = ndi.binary_opening(obj, iterations=1)
    l2, k = ndi.label(obj)
    if k > 1:
        sz = ndi.sum(obj, l2, range(1, k + 1)); obj = l2 == (1 + int(np.argmax(sz)))
    obj = ndi.binary_closing(obj, iterations=3)
    # --- clean: the engraved cast shadow is a fan of long thin horizontal hatch lines
    # hanging off the object. Detect those lines, drop them, and protect the body so the
    # object's own horizontal engraving survives.
    strong = g < 150
    g16 = np.asarray(Image.open(f"/downloads/muse-etch/{f}.png").convert("L")).astype(float)
    fan = ndi.binary_opening(g16 < 235, structure=np.ones((1, 60)))
    fan = np.asarray(Image.fromarray((fan * 255).astype("uint8")).resize((1000, 1000), Image.BILINEAR)) > 120
    fan = ndi.binary_dilation(fan, structure=np.ones((9, 9)))
    body = ndi.binary_fill_holes(strong)
    body = ndi.binary_dilation(ndi.binary_erosion(body, iterations=10), iterations=14)
    obj = obj & (body | ~fan)
    l3, k3 = ndi.label(obj)
    if k3 > 1:
        sz3 = ndi.sum(obj, l3, range(1, k3 + 1))
        obj = np.isin(l3, [i + 1 for i, v in enumerate(sz3) if v >= 150])
    ma = np.asarray(Image.fromarray((obj * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.0)))
    ys, xs = np.where(ma > 40); bb = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    t = np.clip((np.clip(g / 255, 0, 1) - 0.1) / 0.85, 0, 1)[..., None]
    col = (np.array((24, 18, 15)) * (1 - t) + np.array((251, 247, 236)) * t).astype("uint8")
    return Image.fromarray(np.dstack([col, ma]), "RGBA").crop(bb)

done, fallback = [], []
for n in NAMES:
    src = f"/downloads/muse-etch/{n}.png"
    if os.path.exists(src):
        o = colorize(build_clean(n), RT, .35)
        o = paper_sym(o)
        done.append(n)
    else:
        o = Image.open(SRC + n + ".webp").convert("RGBA")
        fallback.append(n)
    o.save(f"{OUT}/sym-{n}.webp", "WEBP", quality=92, method=6)
print("original art:", len(done))
print("fallback:", fallback)
