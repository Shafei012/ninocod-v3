import numpy as np
from PIL import Image, ImageFilter
import scipy.ndimage as ndi

def cut_key(path, tol=95, soft=45, despill=True):
    im = Image.open(path).convert("RGB")
    im = im.resize((1200, max(1, int(1200 * im.height / im.width))), Image.LANCZOS)
    a = np.asarray(im).astype(float)
    border = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    bg = np.median(border, axis=0)
    d = np.sqrt(((a - bg) ** 2).sum(axis=2))
    al = np.clip((d - tol) / soft, 0, 1)
    m = al > 0.5
    l, n = ndi.label(m)
    if n > 1:
        keep = np.zeros_like(m)
        for i in range(1, n + 1):
            c = l == i
            if c.sum() > 0.0004 * m.size:
                keep |= c
        al = np.where(keep, al, 0.0)
    if despill:
        rgb = a.copy()
        gdom = (rgb[..., 1] > rgb[..., 0] + 12) & (rgb[..., 1] > rgb[..., 2] + 12)
        rgb[..., 1] = np.where(gdom, np.maximum(rgb[..., 0], rgb[..., 2]), rgb[..., 1])
        a = rgb
    g = a.mean(axis=2)
    t = np.clip((np.clip(g / 255, 0, 1) - 0.1) / 0.85, 0, 1)[..., None]
    col = (np.array((24, 18, 15)) * (1 - t) + np.array((251, 247, 236)) * t).astype("uint8")
    al8 = np.asarray(Image.fromarray((al * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(0.6)))
    ys, xs = np.where(al8 > 40)
    bb = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    return Image.fromarray(np.dstack([col, al8]), "RGBA").crop(bb)
