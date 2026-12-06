# Four ways to separate the neutral card's field from its frame that are NOT a printed black line.
# Same tones on all four (field 232,220,192 / frame 240,229,206), same grain, same rules.
#   a  inner shadow: the frame sits above the field, a very soft shadow falls on the field from the seam
#   b  tone tilt: the field alone is 8 levels darker, and the seam is a gradient rather than a step
#   c  pressed crease: one very thin dark line with a light line beside it, like a fold under pressure, not ink
#   d  deckled edge: the field's edge is cut by hand and sits a little lower, so the frame's own paper shows under it
# Writes only to cardfx/assets/alt-<letter>.png - nothing in cards/, nothing in the game.
import sys
import numpy as np
from PIL import Image, ImageFilter
from mkcolours_from_red import SRC, ASSETS, lum, field_mask, erode, TW, TH
from mkvariant_neutral import rule_coverage
from mkneutral_plain import blur, GRAIN, MOTTLE

FIELD = np.array((232, 220, 192), np.float32)
FRAME = np.array((240, 229, 206), np.float32)
CREAM = np.array((138, 112, 72), np.float32)


def paper_of(field_rgb, frame_rgb, tone_blur, seed=20261206):
    src = Image.open(SRC)
    a = np.asarray(src.convert("RGB")).astype(np.float32)
    h, w, _ = a.shape
    L = lum(a)
    inside = field_mask(a)
    tone = np.zeros((h, w, 3), np.float32)
    tone[inside] = field_rgb
    tone[~inside] = frame_rgb
    tone = blur(tone, tone_blur)
    rng = np.random.default_rng(seed)
    fine = blur(rng.normal(0, GRAIN, (h, w)) + 128.0, 0.6) - 128.0
    mottle = blur(rng.normal(0, GRAIN * 0.7, (h, w)) + 128.0, 5.0) - 128.0
    core = erode(inside, 20)
    src_mottle = (L - blur(L, 9)) * MOTTLE * core
    paper = np.clip(tone + (fine + mottle + src_mottle)[..., None] + 1.8, 0, 255)
    return blur(paper, 0.7), inside, a, L, rng


def blurf(x, r):
    """blur() works on 0..255 bytes, so a 0..1 float field has to be scaled in and out or it blurs to zero."""
    return blur(x * 255.0, r) / 255.0


def dist_inside(inside, n=14):
    # distance inward from the seam, in 1px erosion steps; everything deeper than n is 99 (not 0 - a 0 there
    # made every interior pixel look like it was on the edge)
    d = np.where(inside, 99, 0).astype(np.int32)
    cur = inside.copy()
    for k in range(1, n + 1):
        nxt = erode(cur, 1)
        d[cur & ~nxt] = k
        cur = nxt
    return d


def finish(paper, inside, a, L):
    rc = rule_coverage(a, inside)
    paper = paper * (1 - rc) + CREAM * rc
    card = inside | (L > 100)
    alpha = np.clip(blur(card.astype(np.float32) * 255.0, 0.8)[..., None] / 255.0, 0, 1)
    return Image.fromarray(np.clip(a * (1 - alpha) + paper * alpha, 0, 255).astype(np.uint8), "RGB")


def variant(letter):
    if letter == "b":
        paper, inside, a, L, rng = paper_of(FIELD - 8.0, FRAME, 6.0)
    else:
        paper, inside, a, L, rng = paper_of(FIELD, FRAME, 3.5)
    h, w = inside.shape

    if letter == "a":       # inner shadow on the field, falling away from the seam
        d = dist_inside(inside, 20)
        sh = np.zeros((h, w), np.float32)
        for k in range(1, 19):
            sh += (d == k) * (0.34 * np.exp(-(k - 1) / 3.8))
        sh = blurf(sh, 0.5)
        paper = paper * (1 - sh[..., None]) + np.array((44, 37, 28), np.float32) * sh[..., None]
        # a very soft lift on the frame just outside the seam (a gradient, not a line): the frame reads as higher
        m = (blur(inside.astype(np.float32) * 255.0, 1.0) / 255.0) > 0.5
        ridge = blur((~m & ~erode(~m, 3)).astype(np.float32) * 255.0, 1.6) / 255.0
        paper = paper + (9.0 * ridge)[..., None]

    elif letter == "c":     # a pressed crease: thin dark groove with a light ridge on the frame side
        m = (blur(inside.astype(np.float32) * 255.0, 1.0) / 255.0) > 0.5
        groove = (m & ~erode(m, 1))
        ridge = (~m & ~erode(~m, 1))
        g = blur(groove.astype(np.float32) * 255.0, 0.5) / 255.0
        r = blur(ridge.astype(np.float32) * 255.0, 0.5) / 255.0
        r = blurf(np.clip(r * 2.2, 0, 1), 0.8)
        g = blurf(g, 0.6)
        paper = paper * (1 - 0.55 * g[..., None]) + np.array((52, 44, 33), np.float32) * (0.55 * g[..., None])
        paper = paper + (16.0 * blurf(r, 1.0))[..., None]

    elif letter == "d":     # deckled edge: the field is cut by hand and sits on top, frame paper shows under it
        d = dist_inside(inside, 16)
        n = blur(rng.normal(0, 1, (h, w)) + 128.0, 4.0) - 128.0
        n = n / (np.abs(n).max() + 1e-6)
        fine = blur(rng.normal(0, 1, (h, w)) + 128.0, 0.7) - 128.0
        fine = fine / (np.abs(fine).max() + 1e-6)
        depth = 7.0 + 4.0 * n + 0.7 * fine          # how far in the cut wanders: 0 at the seam's edge, ~8 at most
        cut = inside & (d <= depth)
        edge = inside & ~cut                          # the field's torn edge
        edge1 = edge & ~erode(edge, 1)
        # under the cut, the frame's own paper shows: shift by the tone difference so the grain survives
        paper = np.where(cut[..., None], paper + (FRAME - FIELD), paper)
        # the torn edge casts a shadow on the frame paper beneath it, fading away from the edge
        w = np.where(cut, np.exp(-(depth - d) / 2.2), 0.0)
        w = blurf(np.clip(w, 0, 1), 0.5) * 0.34          # the lip's contact shadow, tight and dark
        w2 = blurf(cut.astype(np.float32), 3.0) * 0.10     # and a wide soft one so it reads at card size
        w = np.clip(w + w2, 0, 0.45)
        paper = paper * (1 - w[..., None]) + np.array((58, 49, 37), np.float32) * w[..., None]
        # and the cut face of the field catches the light
        paper = paper + (8.0 * blurf(edge.astype(np.float32), 0.5))[..., None]

    elif letter == "e":     # my own fifth idea: the field reads as a sheet lying on the frame, lit from the top left
        card = inside | (L > 100)
        sh = np.roll(np.roll(inside, 3, 0), 4, 1) & ~inside & card      # offset down-right: the drop shadow
        li = np.roll(np.roll(inside, -2, 0), -3, 1) & ~inside & card    # offset up-left: the lit edge
        w = blurf(sh.astype(np.float32), 4.0) * 0.30
        paper = paper * (1 - w[..., None]) + np.array((56, 47, 35), np.float32) * w[..., None]
        paper = paper + (8.0 * blurf(li.astype(np.float32), 2.6))[..., None]

    return finish(paper, inside, a, L)


if __name__ == "__main__":
    for L in "abcde":
        img = variant(L)
        img.save(f"{ASSETS}/alt-{L}.png")
        print("alt", L, img.size)
