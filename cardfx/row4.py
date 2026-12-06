# Row-4 match (2026-12-06 08:27): the six-row sheet's row 4 ("colour subtle + shadow") is his reference for the
# edges, the pattern and the retouching. Measured against our card at the same card height (435px):
#   frame thickness  ref 12-15px   ours 17-18px
#   outer edge wave  ref amp 2.4-3.3px, wavelength 100-210px   ours amp 4.2-6.3px, wavelength 194-388px
#   hairlines        ref contrast 67-95   ours 48-58
#   dots             ref area ~20px2, contrast 116   ours ~54px2, contrast 59
# This module does the three that live in the art (the outer wave is the SVG path in game.js, retuned there):
#   1. thin_frame()  the field grows 4px outward, so the cream frame reads 13-14px instead of 17-18px
#   2. retouch()     the field's hairlines gain ~35% of their contrast, the dots shrink to ~65% and brighten ~1.5x
# The crease is applied afterwards, so it sits on the new seam.
import numpy as np
import scipy.ndimage as ndi
from PIL import Image

HAIR_GAIN = 1.35        # extra contrast on the field's hairline scratches
DOT_SHRINK = 0.65       # new radius / old radius
DOT_BOOST = 1.5         # new peak / old peak


def lum(a):
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


def thin_frame(a, inside, px=4, seed=77):
    """grow the field `px` into the frame, repainting the ring with the field's own colour and grain"""
    inner = ndi.binary_erosion(inside, iterations=px)
    ring = inside & ~inner
    # the field's local colour: a blurred copy of the field only, so the frame never bleeds in
    w = inside.astype(np.float32)
    base = np.stack([ndi.gaussian_filter(a[..., i] * w, 4) for i in range(3)], -1)
    base /= np.maximum(ndi.gaussian_filter(w, 4), 1e-6)[..., None]
    rng = np.random.default_rng(seed)
    grain = rng.normal(0.0, 0.6, (int(ring.sum()), 3)).astype(np.float32)
    out = a.copy()
    out[ring] = base[ring] + grain
    new_inside = ndi.binary_dilation(inside, iterations=px)
    return out, new_inside


def retouch(a, inside, hair_gain=HAIR_GAIN, dot_shrink=DOT_SHRINK, dot_boost=DOT_BOOST):
    out = a.copy()
    core = ndi.binary_erosion(inside, iterations=6)
    med = np.median(a[core], axis=0).astype(np.float32)
    L = lum(a)
    Lm = float(np.median(L[core]))
    # --- hairlines: every bright mark above the field gains a slice of its own contrast
    res = L - ndi.gaussian_filter(L, 7)
    up = np.clip(res - 1.0, 0, None) * inside
    out = out + (up * hair_gain)[..., None]
    # --- dots: shrink to DOT_SHRINK of the radius and brighten DOT_BOOST
    specks = (res > 3.5) & inside
    lab, n = ndi.label(specks)
    h, w = L.shape
    painted = 0
    for i, sl in enumerate(ndi.find_objects(lab)):
        if sl is None:
            continue
        m = lab[sl] == i + 1
        area = int(m.sum())
        if area < 10 or area > 260:
            continue
        ys, xs = np.nonzero(m)
        hh = ys.max() - ys.min() + 1
        ww = xs.max() - xs.min() + 1
        if max(hh, ww) / max(1, min(hh, ww)) > 2.2:
            continue
        cy = ys.mean() + sl[0].start
        cx = xs.mean() + sl[1].start
        peak = float(np.percentile(L[lab == i + 1], 96)) - Lm
        if peak < 4:
            continue
        r_eq = np.sqrt(area / np.pi)
        r_new = max(0.7, r_eq * dot_shrink)
        # wipe the old speck with the field's own colour, then paint the smaller, brighter one
        y0, y1 = max(0, int(cy) - 4), min(h, int(cy) + 5)
        x0, x1 = max(0, int(cx) - 4), min(w, int(cx) + 5)
        yy, xx = np.mgrid[y0:y1, x0:x1]
        g = np.exp(-(((yy - cy) ** 2 + (xx - cx) ** 2) / (2 * r_new ** 2)))
        g = g[..., None]
        old = out[y0:y1, x0:x1]
        out[y0:y1, x0:x1] = old * (1 - g) + (med + peak * dot_boost * g) * g
        painted += 1
    out = np.clip(out, 0, 255)
    print(f"   row4: {painted} dots shrunk x{dot_shrink} and boosted x{dot_boost}, hairlines +{int(hair_gain*100)}%")
    return out


def card_mask(a):
    """the card = everything that is not the dark ground: frame, field and the bright rules/dots"""
    H, W, _ = a.shape
    ring = np.concatenate([a[0:4].reshape(-1, 3), a[-4:].reshape(-1, 3), a[:, 0:4].reshape(-1, 3), a[:, -4:].reshape(-1, 3)])
    bg = np.median(ring, 0)
    bl = float(lum(bg.reshape(1, 1, 3))[0, 0])
    L = lum(a)
    d = np.sqrt(((a - bg) ** 2).sum(2))
    ground = (L < bl + 16) & (d < 44)
    card = ndi.median_filter((~ground).astype(np.uint8), size=3).astype(bool)
    card = ndi.binary_fill_holes(card)
    lab, n = ndi.label(card)
    if n > 1:
        sz = ndi.sum(card, lab, range(1, n + 1))
        card = lab == (1 + int(np.argmax(sz)))
    return card, bg


def silhouette(a, thickness=13.5, waves=((132.0, 1.2, 0.6), (57.0, 0.6, 2.1)),
               edge=(185, 169, 132), edge_mix=0.5):
    """Cut the card's outline so the cream frame follows the FIELD's own edge at a controlled thickness.
    Measured on his card the frame was 17-18px and its outline waved at 4.2-6.3px std with a 194-388px
    wavelength; the sheet's row 4 is a 12-15px frame whose outline waves at 2.4-3.3px with a 100-210px
    wavelength. Following the field edge (which already matches row 4) at 13.5px +- a 1.2px wave gives a
    frame that is the same width all the way round, and an outline that waves at the sheet's scale.
    Outside the new outline: the ground, with a fresh soft shadow."""
    card, bg = card_mask(a)
    ys, xs = np.nonzero(card)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    H, W, _ = a.shape
    # the field: the saturated colour inside the frame
    red = (a[..., 0] - a[..., 1]) > 30
    fld = ndi.binary_fill_holes(red)
    lab, n = ndi.label(fld)
    if n > 1:
        sz = ndi.sum(fld, lab, range(1, n + 1))
        fld = lab == (1 + int(np.argmax(sz)))
    fld = ndi.binary_opening(fld, structure=np.ones((5, 5)))
    fld = ndi.binary_closing(fld, structure=np.ones((5, 5)))
    dist = ndi.distance_transform_edt(~fld)
    yy, xx = np.mgrid[0:H, 0:W]
    dtop, dbot = yy - y0, y1 - yy
    dleft, dright = xx - x0, x1 - xx
    horiz = np.minimum(dtop, dbot) <= np.minimum(dleft, dright)
    s_pos = np.where(horiz, xx, yy).astype(np.float32)
    t = np.full((H, W), thickness, np.float32)
    for lam, amp, ph in waves:
        t = t + amp * np.sin(2 * np.pi * s_pos / lam + ph)
    keep = card & (dist <= t)
    keep = ndi.binary_fill_holes(keep)
    sh = ndi.gaussian_filter(ndi.shift(keep.astype(np.float32), (2, 0), order=1, mode="nearest"), 3.0)
    halo = np.clip(sh - keep, 0, 1)
    ground_px = bg[None, None, :] * (1.0 - 0.55 * halo[..., None])
    out = np.where(keep[..., None], a, ground_px)
    ring = keep & ~ndi.binary_erosion(keep, iterations=1)
    out[ring] = out[ring] * (1 - edge_mix) + np.array(edge, np.float32) * edge_mix
    out = np.clip(out, 0, 255)
    print(f"   row4 silhouette: frame follows the field edge at {thickness}px +- {waves[0][1]}, card {int(keep.sum())} px (was {int(card.sum())})")
    return out, keep
