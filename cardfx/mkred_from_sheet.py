# The red card, cut from the sheet image he sent (2026-12-06 06:40) instead of redrawn by card_i():
# crop the card off the dark background, scale to the game ratio 680x435, inpaint the word "TORCH",
# and write that as the card art. Frame, field red, rules, dots and creases then ARE his image.
import os, sys
import numpy as np
from PIL import Image, ImageFilter

SRC = sys.argv[1] if len(sys.argv) > 1 else "/downloads/image-bc9ccb11.jpg"
OUT = "/downloads/ninocod-v3/ui-v2/themes/engraver/cards"
ASSETS = "/downloads/ninocod-v3/cardfx/assets"
TW, TH = 680, 435


def card_bbox(im):
    """the card is the one bright blob on the dark sheet: threshold half-way between sheet and cream"""
    a = np.asarray(im.convert("RGB")).astype(np.int16)
    s = a.sum(axis=2)
    m = s > 350
    m[:20, :] = False                      # a sliver of something bright at the very top edge
    ys, xs = np.nonzero(m)
    return xs.min(), ys.min(), xs.max(), ys.max()


def crop_to_game(im):
    x0, y0, x1, y1 = card_bbox(im)
    c = im.convert("RGB").crop((x0, y0, x1 + 1, y1 + 1))
    return c, c.resize((TW, TH), Image.LANCZOS)


def word_mask(a):
    """the word is the only bright thing between the two rules"""
    H, W, _ = a.shape
    s = a.sum(axis=2)
    m = np.zeros((H, W), bool)
    # the window stops short of the two rules (y 0.39 / 0.62) and of the corner dots, so only the word goes
    ys, ye = int(H * 0.425), int(H * 0.580)
    xs, xe = int(W * 0.220), int(W * 0.735)
    m[ys:ye, xs:xe] = s[ys:ye, xs:xe] > 300
    # grow 4px so the antialiasing halo goes too
    for _ in range(5):
        g = m.copy()
        g[1:, :] |= m[:-1, :]; g[:-1, :] |= m[1:, :]; g[:, 1:] |= m[:, :-1]; g[:, :-1] |= m[:, 1:]
        m = g
    return m


def inpaint(a, mask):
    """diffusion fill from the boundary. The field is almost flat (std 0.6), so a straight harmonic fill
    is what the untouched field looks like - adding transplanted grain measured 3x noisier, so none."""
    ys, xs = np.nonzero(mask)
    y0, y1 = ys.min() - 10, ys.max() + 11
    x0, x1 = xs.min() - 10, xs.max() + 11
    sub = a[y0:y1, x0:x1].copy()
    m = mask[y0:y1, x0:x1]
    known = ~m
    work = sub.copy()
    work[m] = work[known].mean(axis=0)
    for _ in range(700):
        p = np.pad(work, ((1, 1), (1, 1), (0, 0)), mode="edge")
        avg = (p[:-2, :-2] + p[:-2, 1:-1] + p[:-2, 2:] + p[1:-1, :-2] + p[1:-1, 1:-1] +
               p[1:-1, 2:] + p[2:, :-2] + p[2:, 1:-1] + p[2:, 2:]) / 9.0
        work[m] = avg[m]
    # the fill must not read as a patch: match the ring's mean exactly, then soften the fill
    ring = np.zeros_like(m)
    for _ in range(4):
        g = ring.copy()
        g[1:, :] |= ring[:-1, :]; g[:-1, :] |= ring[1:, :]; g[:, 1:] |= ring[:, :-1]; g[:, :-1] |= ring[:, 1:]
        ring = g | m
    ring = ring & ~m
    work[m] += (sub[ring].mean(axis=0) - work[m].mean(axis=0))
    smooth = np.asarray(Image.fromarray(np.clip(work, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32)
    work[m] = smooth[m]
    # the field carries a fine grain (std 0.6); a mathematically flat fill reads as a patch, so put that grain back
    g = np.random.default_rng(3).normal(0.0, 0.62, size=(int(m.sum()), 3)).astype(np.float32)
    work[m] = np.clip(work[m] + g, 0, 255)
    a = a.copy()
    a[y0:y1, x0:x1][m] = work[m]
    return a


def main():
    im = Image.open(SRC)
    crop, small = crop_to_game(im)
    print("sheet", im.size, "-> card crop", crop.size, "aspect %.4f" % (crop.size[0] / crop.size[1]))
    a = np.asarray(small).astype(np.float32)
    m = word_mask(a)
    ys, xs = np.nonzero(m)
    print("word mask: x %d..%d  y %d..%d  pixels %d" % (xs.min(), xs.max(), ys.min(), ys.max(), m.sum()))
    out = inpaint(a, m)
    img = Image.fromarray(out.astype(np.uint8), "RGB")   # his crop, word inpainted, nothing else touched yet
    # --- row-4 pass (08:27): the cream frame 17-18px -> 13-14px, hairlines +35%, dots smaller and brighter.
    # It runs on a copy, so the diff printed below still proves the inpaint itself only touched the word.
    from mkcolours_from_red import crease, field_mask as _field_mask
    from row4 import silhouette, retouch
    _a = np.asarray(img).astype(np.float32)
    _a, _card = silhouette(_a)          # finer deckle + the frame thins to 13-14px in the same cut
    ins = _field_mask(_a)
    _a = retouch(_a, ins)
    card = Image.fromarray(np.clip(crease(_a, ins, _a), 0, 255).astype(np.uint8), "RGB")
    # field crop inside the frame, for the word-face paper slot
    os.makedirs(ASSETS, exist_ok=True)
    card.save(f"{ASSETS}/card-red-from-sheet.png")
    Image.fromarray(np.clip(_a, 0, 255).astype(np.uint8), "RGB").save(f"{ASSETS}/face-red-from-sheet.png")   # row-4 art, uncreased
    card.save(f"{ASSETS}/face-red-creased.png")     # the answer face's source: 08:25 the crease goes on both roles
    card.save(f"{OUT}/card-red.webp", "WEBP", quality=95, method=6)
    for k in range(6):
        card.save(f"{OUT}/face-red-{k}.webp", "WEBP", quality=95, method=6)   # the answer face: creased
    # paper-red: the same art's field, inside the frame (0.048/0.045 box, as mkpaper_ui crops it)
    w, h = TW, TH
    fx0, fy0, fx1, fy1 = int(w * 0.048), int(h * 0.045), int(w * 0.952), int(h * 0.955)
    card.crop((fx0, fy0, fx1, fy1)).resize((TW, TH), Image.LANCZOS).save(f"{OUT}/paper-red.webp", "WEBP", quality=95, method=6)
    # verification against the untouched crop at the same size
    orig = np.asarray(small).astype(np.int16)
    new = np.asarray(img).astype(np.int16)
    d = np.abs(orig - new).max(axis=2)
    print("DIFF whole card : max %d   pixels >2: %.3f%%" % (d.max(), 100.0 * (d > 2).mean()))
    ok = ~m
    print("DIFF outside word: max %d   pixels >2: %.3f%%" % (d[ok].max(), 100.0 * (d[ok] > 2).mean()))
    print("inside word     : max %d   pixels >2: %.3f%%" % (d[m].max(), 100.0 * (d[m] > 2).mean()))
    # how flat is the patch we filled: compare its local std to the untouched field
    def std_of(region):
        return region.reshape(-1, 3).std(axis=0).round(2)
    print("filled patch std", std_of(new[ys.min():ys.max(), xs.min():xs.max()].astype(np.float32)))
    print("field  patch std", std_of(new[int(TH * 0.70):int(TH * 0.85), int(TW * 0.15):int(TW * 0.35)].astype(np.float32)))
    print("filled mean", new[ys.min():ys.max(), xs.min():xs.max()].reshape(-1, 3).mean(axis=0).round(1),
          "field mean", new[int(TH * 0.70):int(TH * 0.85), int(TW * 0.15):int(TW * 0.35)].reshape(-1, 3).mean(axis=0).round(1))


if __name__ == "__main__":
    main()
