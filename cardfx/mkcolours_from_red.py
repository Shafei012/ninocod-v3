# The other three fields, from the same cut card: same frame, same rules, same dots, same creases, same grain.
# Only the field colour changes, to the theme's current tokens (cbase FILL / --rv-*): blue 52,80,111,
# neutral 232,220,192, black 20,20,22. Nothing is redrawn: the red card's own pixels carry the design.
#
# How: every pixel inside the field is read as (ink coverage, shading). The shading comes from the pixel's
# luminance against the field's median; the ink coverage from how far it is toward the cream of the rules.
# The new pixel is  target*shading*(1-alpha) + ink*alpha, so antialiased rule edges blend instead of clipping.
import numpy as np
from PIL import Image

CARDS = "/downloads/ninocod-v3/ui-v2/themes/engraver/cards"
ASSETS = "/downloads/ninocod-v3/cardfx/assets"
SRC = f"{ASSETS}/card-red-from-sheet.png"
TW, TH = 680, 435
FIELDS = {"blue": (52, 80, 111), "neutral": (216, 205, 179), "black": (20, 20, 22)}
FRAME_CREAM = (240, 229, 206)     # the frame in his card, and the colour of its highlights
INK_ON_LIGHT = (138, 112, 72)      # --rv-rule #8a7048: the dark rule the current design uses on a light field
SPECK_ON_LIGHT = (111, 90, 58)     # the same ink, a shade deeper, for the weathering on a light field


def lum(a):
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


def shift(m, k):
    for _ in range(k):
        g = m.copy()
        g[1:, :] |= m[:-1, :]; g[:-1, :] |= m[1:, :]; g[:, 1:] |= m[:, :-1]; g[:, :-1] |= m[:, 1:]
        m = g
    return m


def erode(m, k):
    for _ in range(k):
        m = m & ~shift(~m, 1)
    return m


def field_mask(a):
    """The field's exact region: everything the frame does not reach. The frame is connected to the card's
    border through non-red pixels, the rules and dots inside the field are not, so a flood fill from the
    border separates them without rounding the field's corners (a morphological closing did round them,
    which made the frame look thicker in the corners)."""
    red = (a[..., 0] - a[..., 1]) > 30
    outside = np.zeros_like(red)
    outside[0, :] = outside[-1, :] = True
    outside[:, 0] = outside[:, -1] = True
    outside &= ~red
    for _ in range(400):
        g = outside.copy()
        g[1:, :] |= outside[:-1, :]; g[:-1, :] |= outside[1:, :]
        g[:, 1:] |= outside[:, :-1]; g[:, :-1] |= outside[:, 1:]
        g &= ~red
        if (g == outside).all():
            break
        outside = g
    return ~outside


def field_alpha(a, inside):
    """1 inside the field, 0 on the frame, and a soft ramp across the antialiased boundary: a hard edge
    left a red rim on the recoloured cards, which reads as a dark line on the cream one."""
    soft = np.clip(((a[..., 0] - a[..., 1]) - 12.0) / 25.0, 0, 1)
    # a slightly firmer ramp: a half-covered pixel kept a trace of the red source, which read as a
    # 5-level dark hairline between the frame and the cream field
    alpha = np.clip(np.maximum(inside.astype(np.float32), soft * 1.7), 0, 1)
    return alpha[..., None]


def ink_mask(a, inside):
    """the two rules and their end dots: long horizontal bright runs, not the curved creases"""
    L = lum(a)
    Lf = float(np.median(L[inside]))
    bright = (L > Lf + 25) & inside
    h, w = inside.shape
    m = np.zeros_like(inside)
    for y in range(h):
        # only the two rules: they sit at 0.34 and 0.66 of the card. Without this band the field's own
        # top and bottom edges (long bright runs where the frame meets the field) were taken for rules
        # and painted with the rule colour, which is what read as dark brown lines on the cream card.
        if not (0.25 * h <= y <= 0.75 * h):
            continue
        if bright[y, int(w * 0.20):int(w * 0.80)].sum() > 150:
            # x limited to the rule's span: the frame is bright too, and painting it with the rule
            # colour left dark ticks on the frame at the rules' height
            m[y, int(w * 0.10):int(w * 0.90)] = bright[y, int(w * 0.10):int(w * 0.90)]
    return shift(m, 2) & inside


def _blur8(arr, r):
    from PIL import ImageFilter
    return np.asarray(Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(r)), np.float32)


def crease(out, inside, src=None):
    """The pressed crease (option C) matched to row 4's seam. Measured on the sheet at mid height the seam reads
    cream frame 221-225 -> a 1px LIGHT ridge 238-239 (+15, frame side) -> a 1px hard DARK line -> field, where
    the dark line sits at ~0.10 of the field's own value on the dark fields (4 on red, 16 on blue, 0 on black)
    and ~0.35 on the cream one (78 against a 220 field). No inversion: the sheet does not invert it.
    The two lines are placed on the seam's own antialiased ramp (alpha .15-.45 for the ridge, .45-.75 for the
    groove), not on the field mask's binary edge, which sits 2-3px inside the visible seam."""
    m = inside
    a = src if src is not None else out
    al = field_alpha(a, m)[..., 0]
    ridge = (al > 0.12) & (al <= 0.45)
    groove = (al > 0.45) & (al <= 0.85)
    # his own art carries a 1px bright rim just inside the field edge; the sheet has no such rim, the dark line
    # takes its place, so the rim is painted back to the field colour first
    rim = (al > 0.85) & m & ~erode(m, 3)
    L = lum(out)
    field_lum = float(np.mean(L[m])) if m.any() else 0.0
    k = 0.35 if field_lum >= 140 else 0.10
    o = out.copy()
    if rim.any():
        ref = np.median(out[erode(m, 8)], axis=0)
        o[rim] = ref
    o[groove] = o[groove] * k
    o[ridge] = np.clip(o[ridge] + 15.0, 0, 255)
    for i in range(3):
        o[..., i] = ndi_uniform(o[..., i])
    return o


def ndi_uniform(ch):
    from PIL import ImageFilter
    im = Image.fromarray(np.clip(ch, 0, 255).astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(0.5))
    return np.asarray(im, np.float32)


def recolour(src, target, ink, specks=None, dark_k=1.1):
    """every pixel inside the field is  field colour + an overlay (white for creases and highlights,
    the rule colour for the rules and dots). Recover the overlay's coverage from the luminance, then
    put the overlay back on the new field colour. `specks` is for the light field: the source's
    weathering is BRIGHTER than its field, and a cream speck on a cream field is invisible, so on the
    neutral card the same coverage is painted dark instead - the same marks, read as engraving."""
    a = np.asarray(src.convert("RGB")).astype(np.float32)
    L = lum(a)
    inside = field_mask(a)
    Lf = float(np.median(L[inside]))
    a_cov = np.clip((L - Lf) / (255.0 - Lf), 0, 1)[..., None]          # overlay coverage
    inkp = ink_mask(a, inside)[..., None]
    # the highlight overlay is the frame's own cream, not pure white: white reconstructed the frame's
    # edge as a bright halo on the light field (a light line between frame and field)
    base = np.array(target, np.float32)
    core = erode(inside, 3)          # the overlay and the darkening stay off the frame->field boundary:
    a_cov = a_cov * core[..., None]   # a half-covered edge pixel otherwise carried a 1px light (or dark)
                                      # hairline of the source's own antialiasing
    if specks is None:
        overlay = np.array(FRAME_CREAM, np.float32) * (1 - inkp) + np.array(ink, np.float32) * inkp
        new = base * (1 - a_cov) + overlay * a_cov
    else:
        # light field: the source's weathering is brighter than its own field, and a cream speck on a cream
        # field is invisible. Keep the marks' shapes and their antialiasing by darkening the field where the
        # source is brighter - a multiply, not a painted blob - and keep it clear of the field's boundary so
        # no dark rim appears between the frame and the field.
        from PIL import ImageFilter
        h, w = inside.shape
        # the marks, smoothed just enough to lose the photo's jpeg blocking and keep the specks
        r8 = (np.clip((L / Lf - 1.0) / 2.0, 0, 1) * 255).astype(np.uint8)
        r8 = np.asarray(Image.fromarray(r8, "L").filter(ImageFilter.GaussianBlur(1.0)), np.float32) / 255.0
        shade = np.clip(1.0 + 2.0 * r8, 1.0, 3.0) ** -dark_k
        # fade the darkening out over ~7px so the field's edge against the frame stays one clean step
        deep = erode(inside, 10)
        soft = np.asarray(Image.fromarray((deep * 255).astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(3.0)), np.float32) / 255.0
        shade = 1.0 + (shade - 1.0) * soft
        new = base * shade[..., None]
        # the two rules keep their own ink and their own (antialiased) thickness: coverage straight from the
        # luminance inside the rule rows, no dilation
        rows = np.zeros_like(inside)
        bright = (L > Lf + 18) & inside
        for y in range(int(0.25 * h), int(0.75 * h) + 1):
            if bright[y, int(w * 0.20):int(w * 0.80)].sum() > 150:
                rows[y, int(w * 0.10):int(w * 0.90)] = True
        rule_cov = (np.clip((L - (Lf + 18)) / 90.0, 0, 1) * rows)[..., None]
        new = new * (1 - rule_cov) + np.array(ink, np.float32) * rule_cov
    new = np.clip(new, 0, 255)
    alpha = field_alpha(a, inside)
    out = np.clip(a * (1 - alpha) + new * alpha, 0, 255)
    return Image.fromarray(out.astype(np.uint8), "RGB"), inside


def main():
    src = Image.open(SRC)
    a0 = np.asarray(src.convert("RGB")).astype(np.float32)
    inside = field_mask(a0)
    for name, target in FIELDS.items():
        ink = INK_ON_LIGHT if name == "neutral" else (238, 228, 208)   # the source's own cream
        img, ins = recolour(src, target, ink, SPECK_ON_LIGHT if name == "neutral" else None)
        # the crease is the word card's, not the answer card's: the answer (symbol) face keeps the approved art
        card = Image.fromarray(np.clip(crease(np.asarray(img).astype(np.float32), ins, np.asarray(img).astype(np.float32)), 0, 255).astype(np.uint8), "RGB")
        card.save(f"{ASSETS}/card-{name}-from-sheet.png")
        img.save(f"{ASSETS}/face-{name}-from-sheet.png")   # the uncreased record of the same art
        card.save(f"{ASSETS}/face-{name}-creased.png")     # the answer face's source: the crease is on both roles
        card.save(f"{CARDS}/card-{name}.webp", "WEBP", quality=95, method=6)
        face = "cream" if name == "neutral" else name
        for k in range(6):
            card.save(f"{CARDS}/face-{face}-{k}.webp", "WEBP", quality=95, method=6)   # the answer face: creased
        fx0, fy0, fx1, fy1 = int(TW * 0.048), int(TH * 0.045), int(TW * 0.952), int(TH * 0.955)
        card.crop((fx0, fy0, fx1, fy1)).resize((TW, TH), Image.LANCZOS).save(f"{CARDS}/paper-{face}.webp", "WEBP", quality=95, method=6)
        b = np.asarray(card).astype(np.float32)
        band = b[int(TH * 0.70):int(TH * 0.85), int(TW * 0.15):int(TW * 0.35)].reshape(-1, 3).mean(axis=0)
        inkpx = inside & (lum(b) > 200) & ((b[...,0]-b[...,1]) < 25)
        rule = b[inkpx].mean(axis=0) if inkpx.any() else np.zeros(3)
        frame = b[int(TH * 0.02), int(TW * 0.5)]
        print(f"{name:8s} field {band.round(1)} target {target}  rule {rule.round(0)}  frame {frame.round(0)}")
    print("done")


if __name__ == "__main__":
    main()
