# Four neutral looks, all cut from the same card so the frame, the rules, the dots and the creases are his own:
#   a  old paper   - field 208,196,168, cream frame, dark specks, clear step between field and frame
#   b  inverted    - field 232,220,192, the FRAME darker (216,205,179) so the border reads instead of the field
#   c  clean       - field 232,220,192, no specks at all, only a soft shade toward the edges
#   d  inner rule  - like c plus a thin inset hairline that follows the frame's own wavy shape
import numpy as np
from PIL import Image, ImageFilter
from mkcolours_from_red import (SRC, ASSETS, lum, shift, erode, field_mask, field_alpha, recolour,
                               INK_ON_LIGHT, SPECK_ON_LIGHT, FRAME_CREAM)

TW, TH = 680, 435
OUT = {"a": f"{ASSETS}/card-neutral-a-from-sheet.png", "b": f"{ASSETS}/card-neutral-b-from-sheet.png",
       "c": f"{ASSETS}/card-neutral-c-from-sheet.png", "d": f"{ASSETS}/card-neutral-d-from-sheet.png",
       "a2": f"{ASSETS}/card-neutral-a2-from-sheet.png"}


def soft_mask(inside, k=10, blur=3.0):
    deep = erode(inside, k)
    return np.asarray(Image.fromarray((deep * 255).astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(blur)),
                      np.float32) / 255.0


def rule_coverage(a, inside):
    """the two rules and their end dots, as a soft coverage taken straight from the source's luminance:
    same shape and antialiasing as his card, painted in whatever ink the caller wants"""
    L = lum(a)
    Lf = float(np.median(L[inside]))
    h, w = inside.shape
    rows = np.zeros_like(inside)
    bright = (L > Lf + 18) & inside
    for y in range(int(0.25 * h), int(0.75 * h) + 1):
        if bright[y, int(w * 0.20):int(w * 0.80)].sum() > 150:
            rows[y, int(w * 0.10):int(w * 0.90)] = True
    return (np.clip((L - (Lf + 18)) / 90.0, 0, 1) * rows)[..., None]


def flat(src, target, ink, edge_shade=0.0, inset_rule=False):
    """a field of one colour, no specks: optionally a soft shade toward the edges, optionally a thin
    hairline inset from the frame that follows the frame's own shape"""
    a = np.asarray(src.convert("RGB")).astype(np.float32)
    inside = field_mask(a)
    base = np.array(target, np.float32)
    new = np.tile(base, (a.shape[0], a.shape[1], 1))
    if edge_shade:
        new *= (1.0 - edge_shade * (1.0 - soft_mask(inside, 12, 4.0)))[..., None]
    # the two rules and their dots belong to the card: they are on every other colour, so they stay here too
    rc = rule_coverage(a, inside)
    new = new * (1 - rc) + np.array(ink, np.float32) * rc
    if inset_rule:
        # the hairline follows a SMOOTHED field shape: the source's own edge is noisy, and a hairline drawn on
        # it came out wobbly with gaps
        sm = np.asarray(Image.fromarray((inside * 255).astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(6.0)),
                        np.float32) / 255.0
        smooth = sm > 0.5
        ring = erode(smooth, 24) & ~erode(smooth, 27)
        ring = np.asarray(Image.fromarray((ring * 255).astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(0.8)),
                          np.float32)[..., None] / 255.0
        new = new * (1 - ring) + np.array(ink, np.float32) * ring
    alpha = field_alpha(a, inside)
    out = np.clip(a * (1 - alpha) + new * alpha, 0, 255)
    return Image.fromarray(out.astype(np.uint8), "RGB")


def main():
    src = Image.open(SRC)
    # a: old paper - the dark-mark path that already exists, on a deeper field
    img, _ = recolour(src, (208, 196, 168), INK_ON_LIGHT, SPECK_ON_LIGHT)
    img.save(OUT["a"])
    # a2: the same card with softer specks - darkest speck ~150 instead of ~113, for comparison
    img, _ = recolour(src, (208, 196, 168), INK_ON_LIGHT, SPECK_ON_LIGHT, dark_k=0.45)
    img.save(OUT["a2"])
    # b: inverted - light field, the frame carries the darker tone; fewer marks so the card stays quiet
    img, _ = recolour(src, (232, 220, 192), INK_ON_LIGHT, SPECK_ON_LIGHT)
    b = np.asarray(img).astype(np.float32)
    a0 = np.asarray(src.convert("RGB")).astype(np.float32)
    inside = field_mask(a0)
    frame = (~inside) & (lum(a0) > 150)
    scale = np.array([216, 205, 179], np.float32) / np.array(FRAME_CREAM, np.float32)
    b[frame] = np.clip(b[frame] * scale, 0, 255)
    Image.fromarray(b.astype(np.uint8), "RGB").save(OUT["b"])
    # c: clean
    flat(src, (232, 220, 192), INK_ON_LIGHT, edge_shade=0.07).save(OUT["c"])
    # d: clean + inner hairline
    flat(src, (232, 220, 192), INK_ON_LIGHT, edge_shade=0.03, inset_rule=True).save(OUT["d"])
    for k, p in OUT.items():
        a = np.asarray(Image.open(p).convert("RGB")).astype(np.float32)
        L = lum(a)
        print(k, "field", a[int(TH * .35):int(TH * .45), int(TW * .4):int(TW * .6)].reshape(-1, 3).mean(0).round(0),
              "frame", a[int(TH * .02), int(TW * .5)].round(0))


if __name__ == "__main__":
    main()
