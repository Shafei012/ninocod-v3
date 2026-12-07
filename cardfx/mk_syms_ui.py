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

def src_parts(f):
    """(ink density, greenness) from a white- or chroma-green-background engraving.
    density: paper=255, ink=0, colour is rebuilt from it so no green fringe survives.
    greenness: 1 on chroma-green paper, 0 on white paper and on white detail."""
    a = np.asarray(Image.open(f"/downloads/muse-etch/{f}.png").convert("RGB")).astype("float32")
    lum = a[..., 0] * .2126 + a[..., 1] * .7152 + a[..., 2] * .0722
    gn = np.clip((a[..., 1] - np.maximum(a[..., 0], a[..., 2])) / 255.0, 0, 1)
    return np.maximum(lum, gn * 255.0), gn

def src_gray(f):
    """Ink-density grayscale (paper=255, ink=0) from either a white-background or a
    chroma-green-background engraving. Green background is keyed by saturation, so no
    green fringe can survive: colour is rebuilt from this density map, never from the
    source RGB. max(luminance, greenness) keeps white-background art byte-for-byte as
    before while keying a green background to pure paper."""
    return src_parts(f)[0]

def build_clean(f):
    """build_obj() from sat.py + clean(): keep the object's own ink silhouette only."""
    G, GN = src_parts(f)
    g = np.asarray(Image.fromarray(G.astype("uint8")).resize((1000, 1000), Image.LANCZOS)).astype(float)
    gn1k = np.asarray(Image.fromarray((GN * 255).astype("uint8")).resize((1000, 1000), Image.LANCZOS)).astype(float) / 255.0
    lab, n = ndi.label(g > 235)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    obj = ~np.isin(lab, list(edge)); obj = ndi.binary_opening(obj, iterations=1)
    l2, k = ndi.label(obj)
    if k > 1:
        sz = ndi.sum(obj, l2, range(1, k + 1)); obj = l2 == (1 + int(np.argmax(sz)))
    # a large enclosed paper region is background showing through the object (the gap inside a
    # coiled snake, the open middle of the wreath), not ink: key it out. Small enclosed regions
    # stay, because those are the object's own white detail.
    paper = g > 235
    lp, npap = ndi.label(paper)
    border = set(np.unique(np.concatenate([lp[0], lp[-1], lp[:, 0], lp[:, -1]]))) - {0}
    if npap:
        areas = ndi.sum(paper, lp, range(1, npap + 1))
        big_holes = [i + 1 for i, a in enumerate(areas) if a > 5000 and (i + 1) not in border
                     and float(gn1k[lp == i + 1].mean()) > 0.6]
        if big_holes:
            obj = obj & ~np.isin(lp, big_holes)
    obj = ndi.binary_closing(obj, iterations=3)
    # --- clean: the engraved cast shadow is a fan of long thin horizontal hatch lines
    # hanging off the object. Detect those lines, drop them, and protect the body so the
    # object's own horizontal engraving survives.
    strong = g < 150
    g16 = G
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
