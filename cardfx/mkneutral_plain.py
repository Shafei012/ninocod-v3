# The neutral card as the h1 card is: one sheet of paper. Field 232,220,192, frame 240,229,206, no dark specks,
# no inner line, no darkening - the two tones are close, so what has to carry the difference is TEXTURE, not a line:
# both regions take the same grain (one seeded noise field, plus the source's own mottle at reduced strength) and the
# tone step between them is softened over ~2.5px, the way the h1 card's own edge reads. The rules and their dots stay,
# in the frame's cream, as on the h1 card.
import numpy as np
from PIL import Image, ImageFilter
from mkcolours_from_red import SRC, ASSETS, CARDS, lum, field_mask, erode, TW, TH

FIELD = (232, 220, 192)
FRAME = (240, 229, 206)
CREAM = (138, 112, 72)   # --rv-rule #8a7048: the rules and dots stay readable on a cream field
GRAIN = 4.2          # levels of fine grain, the same everywhere
MOTTLE = 0.55        # how much of the source's own paper mottle survives
CREASE = "--plain" not in __import__("sys").argv   # the pressed crease he chose (C); --plain builds it without


def blur(arr, r):
    if arr.ndim == 3:
        return np.stack([np.asarray(Image.fromarray(arr[..., i].astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(r)), np.float32) for i in range(3)], -1)
    return np.asarray(Image.fromarray(arr.astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(r)), np.float32)


def main():
    src = Image.open(SRC)
    a = np.asarray(src.convert("RGB")).astype(np.float32)
    h, w, _ = a.shape
    L = lum(a)
    inside = field_mask(a)

    # the two word-card rules are not part of this art: fill their rows from the paper above and below
    k = h / float(TH)
    for lo, hi in ((int(124 * k), int(154 * k)), (int(274 * k), int(304 * k))):
        top = a[lo - 2:lo].mean(0)
        bot = a[hi:hi + 2].mean(0)
        for i, r in enumerate(range(lo, hi)):
            t = (i + 1) / (hi - lo + 1)
            a[r] = np.where(inside[r][:, None], top * (1 - t) + bot * t, a[r])
    L = lum(a)

    # one tone map, then a soft step where the frame meets the field
    tone = np.zeros((h, w, 3), np.float32)
    tone[inside] = FIELD
    tone[~inside] = FRAME
    tone = blur(tone, 3.5)

    # the same grain on both regions: a seeded fine noise plus a wider mottle, plus a little of the source's own
    rng = np.random.default_rng(20261206)
    # (PIL only blurs unsigned bytes, so the signed noise is shifted into range and shifted back)
    fine = blur(rng.normal(0, GRAIN, (h, w)) + 128.0, 0.6) - 128.0
    mottle = blur(rng.normal(0, GRAIN * 0.7, (h, w)) + 128.0, 5.0) - 128.0
    # the source's own mottle, but not near the card's edge: there the 9px blur pulls in the dark background
    # and the mottle turns into a bright rim
    core = erode(inside, 20)
    src_mottle = (L - blur(L, 9)) * MOTTLE * core   # field only: on the 20px frame a 9px blur drags in
                                                     # the field and the background and the frame turns white
    texture = fine + mottle + src_mottle

    paper = np.clip(tone + texture[..., None] + 1.8, 0, 255)   # +1.8: the texture's mean is a shade under 0
    # a 0.7px blur over the whole card: it keeps the grain but takes out the 1px bright ring that the tone
    # transition leaves on the frame->field boundary
    paper = blur(paper, 0.7)

    # The uncreased paper, kept as the record of the art he approved BEFORE the crease (08:20-08:22). At 08:25
    # he asked for the crease on the answer faces too, so the faces are now built from the creased sheet below.
    paper_faces = paper.copy()

    # The pressed crease he chose (option C), on the word card only: a 1px groove on the seam with a light ridge
    # on the frame side, like a fold in the paper under pressure rather than printed ink. The mask is smoothed 1px
    # first, because its raw contour carries stair-steps from the photo.
    if CREASE:
        m = (blur(inside.astype(np.float32) * 255.0, 1.0) / 255.0) > 0.5
        groove = (m & ~erode(m, 1))
        ridge = (~m & ~erode(~m, 1))
        g = blur(groove.astype(np.float32) * 255.0, 0.5) / 255.0
        r = blur(ridge.astype(np.float32) * 255.0, 0.5) / 255.0
        r = blur(np.clip(r * 2.2, 0, 1) * 255.0, 0.8) / 255.0
        g = blur(g * 255.0, 0.6) / 255.0
        paper = paper * (1 - 0.55 * g[..., None]) + np.array((52, 44, 33), np.float32) * (0.55 * g[..., None])
        paper = paper + (16.0 * blur(r * 255.0, 1.0) / 255.0)[..., None]

    # the two rules and their end dots, in the frame's cream (both faces carry them; the faces are stripped later)
    # the two rules belong to the word card only (drawn in the SVG); the paper and the answer face stay clean

    # outside the card the source stays (its own silhouette, antialiased against the dark background):
    # the card is the field plus the bright frame, and a 1px blur of that mask keeps the outer edge soft
    card = inside | (L > 100)
    alpha = np.clip(blur(card.astype(np.float32) * 255.0, 0.8)[..., None] / 255.0, 0, 1)
    img = Image.fromarray(np.clip(a * (1 - alpha) + paper * alpha, 0, 255).astype(np.uint8), "RGB")
    faces = Image.fromarray(np.clip(a * (1 - alpha) + paper_faces * alpha, 0, 255).astype(np.uint8), "RGB")
    img.save(f"{ASSETS}/card-neutral{'' if CREASE else '-plain'}.png")
    faces.save(f"{ASSETS}/face-neutral-from-sheet.png")   # the uncreased record of the same art
    img.save(f"{ASSETS}/face-neutral-creased.png")        # the answer face's source: crease on both roles
    img.save(f"{CARDS}/card-neutral.webp", "WEBP", quality=95, method=6)
    for k in range(6):
        img.save(f"{CARDS}/face-cream-{k}.webp", "WEBP", quality=95, method=6)
    fx0, fy0, fx1, fy1 = int(TW * .048), int(TH * .045), int(TW * .952), int(TH * .955)
    img.crop((fx0, fy0, fx1, fy1)).resize((TW, TH), Image.LANCZOS).save(f"{CARDS}/paper-cream.webp", "WEBP", quality=95, method=6)
    b = np.asarray(img).astype(np.float32)
    print("field", b[int(TH * .35):int(TH * .45), int(TW * .4):int(TW * .6)].reshape(-1, 3).mean(0).round(1),
          "frame", b[int(TH * .02), int(TW * .5)].round(0))


if __name__ == "__main__":
    main()
