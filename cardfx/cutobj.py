import numpy as np
from PIL import Image, ImageFilter
import scipy.ndimage as ndi

def cut_obj(path, outer_white=240, hole_white=225, min_hole=0.0008, skip_holes=False):
    im = Image.open(path).convert("RGB")
    im = im.resize((1200, max(1, int(1200 * im.height / im.width))), Image.LANCZOS)
    a = np.asarray(im).astype(float); g = a.mean(axis=2); H, W = g.shape
    # 1. background connected to the border: strict white, so object edges are not nibbled
    Bo = (a[..., 0] > outer_white) & (a[..., 1] > outer_white) & (a[..., 2] > outer_white)
    lab, _ = ndi.label(Bo)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    hole = np.isin(lab, list(edge)) if edge else np.zeros_like(Bo)
    # 2. enclosed gaps: softer white, only flat regions (real see-through gaps), no big area floor
    Bh = g > hole_white
    l2, k2 = ndi.label(Bh)
    for r in range(1, k2 + 1) if not skip_holes else ():
        m = l2 == r
        if hole[m].any():
            continue
        ar = int(m.sum())
        if ar < min_hole * H * W:
            continue
        if g[m].mean() >= 251 and g[m].std() <= 6.0:
            hole |= m
    obj = ~hole
    l3, k3 = ndi.label(obj)
    if k3 > 1:
        sz = ndi.sum(obj, l3, range(1, k3 + 1)); obj = l3 == (1 + int(np.argmax(sz)))
    obj = ndi.binary_closing(obj, iterations=1) & ~hole
    ma = np.asarray(Image.fromarray((obj * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(0.8)))
    ys, xs = np.where(ma > 40); bb = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    t = np.clip((np.clip(g / 255, 0, 1) - 0.1) / 0.85, 0, 1)[..., None]
    col = (np.array((24, 18, 15)) * (1 - t) + np.array((251, 247, 236)) * t).astype("uint8")
    return Image.fromarray(np.dstack([col, ma]), "RGBA").crop(bb)
