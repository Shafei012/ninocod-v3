# The revealed (symbol) face has no horizontal rules - his sheet's symbol card has only the frame, the scattered
# dots and the creases. The crease is on both roles since 08:25 (he marked the neutral answer card). The word face keeps the rules (they frame the word there). Same pixels otherwise.
# The rules are two thin horizontal lines: they are lifted out by interpolating the rows above and below them,
# plus the field's own grain, so nothing is redrawn.
import numpy as np
from PIL import Image

CARDS = "/downloads/ninocod-v3/ui-v2/themes/engraver/cards"
ASSETS = "/downloads/ninocod-v3/cardfx/assets"
COLOURS = {"red": "red", "blue": "blue", "neutral": "cream", "black": "black"}


def rule_bands(a):
    """the two rules are the only long horizontal lines inside the field: bright on red/blue/black,
    darker than the field on the neutral card, so the test is |L - field L| in either direction."""
    L = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
    h, w = L.shape
    Lf = float(np.median(L[int(h * 0.60):int(h * 0.80), int(w * 0.20):int(w * 0.50)]))
    cand = np.abs(L - Lf) > 18
    rows = [y for y in range(int(h * 0.15), int(h * 0.85))
            if cand[y, int(w * 0.25):int(w * 0.75)].sum() > 150]
    bands = []
    for y in rows:
        if bands and y - bands[-1][-1] <= 2:
            bands[-1].append(y)
        else:
            bands.append([y])
    return bands, cand, Lf


def run_around(row, x_centre):
    """the contiguous lit run containing the card's centre: that is the rule between its two end dots"""
    if not row[x_centre]:
        return None
    x0 = x_centre
    while x0 > 0 and row[x0 - 1]:
        x0 -= 1
    x1 = x_centre
    while x1 < len(row) - 1 and row[x1 + 1]:
        x1 += 1
    return x0, x1


def remove(a, y0, y1, x0, x1, seed):
    """interpolate the band from the rows above and below it, then add the field's grain"""
    top = a[y0 - 1, x0:x1].copy()
    bot = a[y1 + 1, x0:x1].copy()
    n = y1 - y0 + 1
    for i in range(n):
        t = (i + 1) / (n + 1)
        a[y0 + i, x0:x1] = top * (1 - t) + bot * t
    g = np.random.default_rng(seed).normal(0.0, 0.62, size=(n, x1 - x0, 3)).astype(np.float32)
    a[y0:y1 + 1, x0:x1] = np.clip(a[y0:y1 + 1, x0:x1] + g, 0, 255)
    return a


def rule_extent(a, band, Lf):
    """the rule plus the dot at each tip, as one connected piece: that is the true x range to rebuild.
    The frame is a separate piece (a dark seam separates it), so it is not swallowed."""
    L = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
    h, w = L.shape
    y0, y1 = max(0, band[0] - 3), min(h - 1, band[-1] + 3)
    m = (np.abs(L[y0:y1 + 1] - Lf) > 8)
    # dilate sideways so the tip dot joins the rule across its small gap
    md = m.copy()
    for k in range(1, 7):
        md[:, k:] |= m[:, :-k]
        md[:, :-k] |= m[:, k:]
    ys, xs = np.nonzero(md)
    if len(xs) == 0:
        return None
    cy = (band[0] + band[-1]) // 2 - y0
    row = md[cy]
    # the piece that contains the middle of the card
    start = None
    for x in range(int(w * 0.5), -1, -1):
        if row[x]:
            start = x
            break
    if start is None:
        return None
    x0 = start
    while x0 > 0 and row[x0 - 1]:
        x0 -= 1
    x1 = start
    while x1 < w - 1 and row[x1 + 1]:
        x1 += 1
    # 20px of margin each side: the tip dot can sit just outside the rule's own run
    return max(2, x0 - 32), min(w - 3, x1 + 32)


def main():
    for name, face in COLOURS.items():
        # the answer face is the creased art (08:25: the crease is on both roles); the rules come off here
        src = Image.open(f"{ASSETS}/face-{name}-creased.png").convert("RGB")
        a = np.asarray(src).astype(np.float32)
        h, w, _ = a.shape
        bands, cand, Lf = rule_bands(a)
        done = []
        for band in bands:
            # 08:38 the tip dot and the right half of the rule were still on the answer card: the old window
            # stopped where the field mask broke at the symbol. The rebuild now follows the rule's own extent,
            # dot included, across the whole field.
            ext = rule_extent(a, band, Lf)
            if ext is None:
                continue
            x0, x1 = ext
            # 4 rows each side: the line plus the tip dots (about 8px tall). A wider window would also
            # interpolate away the scattered specks and the crease that sit near the band.
            y0, y1 = max(1, band[0] - 4), min(h - 2, band[-1] + 4)
            a = remove(a, y0, y1, x0, x1, seed=11 + y0)
            done.append((y0, y1, x0, x1))
        L = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
        for (y0, y1, x0, x1) in done:
            band = L[y0:y1 + 1, x0:x1]
            near = np.concatenate([L[max(0, y0 - 7):y0, x0:x1], L[y1 + 1:min(h, y1 + 8), x0:x1]])
            local = float(np.median(near))
            rowdev = float(np.abs(np.median(band, axis=1) - local).max())
            # the line would be one long horizontal run: measure the longest run of pixels off the field
            worst_run = 0
            for r in band:
                d = np.abs(r - local) > 6
                run = best = 0
                for v in d:
                    run = run + 1 if v else 0
                    best = max(best, run)
                worst_run = max(worst_run, best)
            print(f"   {name:8s} y{y0}-{y1} x{x0}-{x1}: longest run off the field = {worst_run}px, row deviation {rowdev:.1f} levels")
        img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGB")
        img.save(f"{ASSETS}/face-{name}-norules.png")
        for k in range(6):
            img.save(f"{CARDS}/face-{face}-{k}.webp", "WEBP", quality=95, method=6)
        print(f"{name:8s} rules removed: {done}")


if __name__ == "__main__":
    main()
