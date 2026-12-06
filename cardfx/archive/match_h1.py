#!/usr/bin/env python3
"""Crop the H1 BAKER card, measure it against our render, build a side-by-side."""
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SHEET = "/downloads/image-c2119a25.jpg"
OURS = "/downloads/ninocod-baker-card.png"
OUT = "/downloads/ninocod-h1-vs-ours.png"
W, H = 680, 460


def find_h1_baker(img):
    """The BAKER card in the H1 column: first cream card band in the left column."""
    a = np.asarray(img.convert("RGB")).astype(int)
    lum = a.sum(axis=2) / 3.0
    cream = lum > 150
    W, H = img.size
    prof = cream[:, :int(0.24 * W)].sum(axis=1)
    bands, st = [], None
    for y, c in enumerate(prof):
        if c > 60 and st is None:
            st = y
        elif c <= 60 and st is not None:
            bands.append((st, y))
            st = None
    cards = [(a0, b0) for a0, b0 in bands if 200 < b0 - a0 < 330]
    if not cards:
        raise SystemExit("no card band found in the H1 column")
    y0, y1 = cards[0]
    sub = cream[y0:y1, :int(0.24 * W)]
    xs = np.where(sub.sum(axis=0) > (y1 - y0) * 0.35)[0]
    x0, x1 = int(xs.min()), int(xs.max())
    return img.crop((x0, y0, x1 + 1, y1 + 1)), (x0, y0, x1, y1)


def metrics(im, label):
    a = np.asarray(im.convert("RGB")).astype(int)
    h, w, _ = a.shape
    lum = a.sum(axis=2) / 3.0
    out = {"label": label, "size": (w, h)}
    paper = lum > 150
    ys, xs = np.where(paper)
    if len(ys):
        cy0, cy1, cx0, cx1 = int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())
        out["card_bbox"] = (cx0, cy0, cx1 - cx0 + 1, cy1 - cy0 + 1)
    else:
        cy0, cy1, cx0, cx1 = 0, h - 1, 0, w - 1
    inner = a[int(cy0 + (cy1 - cy0) * .18):int(cy1 - (cy1 - cy0) * .18),
              int(cx0 + (cx1 - cx0) * .18):int(cx1 - (cx1 - cx0) * .18)]
    out["paper_mean"] = [int(inner[:, :, i].mean()) for i in range(3)]
    out["paper_sd"] = round(float((inner.sum(axis=2) / 3.0).std()), 2)

    dark = (lum < 196) & paper
    interior = np.zeros_like(paper)
    interior[cy0 + 18:cy1 - 17, cx0 + 18:cx1 - 17] = True
    dark = dark & interior
    dark[:cy0 + 2, :] = False
    dark[:cy0 + 3, :] = False
    dark[cy1 - 2:, :] = False
    dark[:, :cx0 + 3] = False
    dark[:, cx1 - 2:] = False
    cw = cx1 - cx0
    rows = dark.sum(axis=1)
    rule_rows = [y for y in range(cy0, cy1) if rows[y] > cw * 0.40]
    if rule_rows:
        groups, cur = [], [rule_rows[0]]
        for y in rule_rows[1:]:
            if y - cur[-1] <= 2:
                cur.append(y)
            else:
                groups.append(cur); cur = [y]
        groups.append(cur)
        groups = [g for g in groups if len(g) <= 8]
        if len(groups) >= 2:
            top, bot = groups[0], groups[-1]
            ty, by = int(np.mean(top)), int(np.mean(bot))
            xs_r = np.where(dark[ty])[0]
            if len(xs_r):
                runs, cur = [], [xs_r[0]]
                for xv in xs_r[1:]:
                    if xv - cur[-1] <= 3: cur.append(xv)
                    else: runs.append(cur); cur = [xv]
                runs.append(cur)
                cur = max(runs, key=len)
                xs_r = np.array(cur)
            out["rule_top_y_pct"] = round((ty - cy0) / (cy1 - cy0) * 100, 1)
            out["rule_bot_y_pct"] = round((by - cy0) / (cy1 - cy0) * 100, 1)
            out["rule_thickness_px"] = (len(top), len(bot))
            out["rule_len_pct"] = round((xs_r.max() - xs_r.min()) / cw * 100, 1)
            out["rule_colour"] = [int(a[ty, int(np.median(xs_r)), i]) for i in range(3)]
    # word: measure independently of rule detection
    y0b = int(cy0 + (cy1 - cy0) * 0.40); y1b = int(cy0 + (cy1 - cy0) * 0.60)
    band = (lum < 120)[y0b:y1b] & interior[y0b:y1b]
    wy, wx = np.where(band)
    if len(wy):
        out["word_h_px"] = int(wy.max() - wy.min() + 1)
        out["word_w_pct"] = round((wx.max() - wx.min() + 1) / cw * 100, 1)
        out["word_cy_pct"] = round((float(wy.mean()) + y0b - cy0) / (cy1 - cy0) * 100, 1)
        px = a[wy + y0b, wx]
        out["ink_rgb"] = [int(np.percentile(px[:, k], 20)) for k in range(3)]
    devs = []
    for y in range(int(cy0 + (cy1 - cy0) * .25), int(cy1 - (cy1 - cy0) * .25)):
        xr = np.where(paper[y])[0]
        if len(xr):
            devs.append(xr.min())
    if devs:
        out["left_edge_sd_px"] = round(float(np.std(devs)), 2)
        out["left_edge_range_px"] = (int(min(devs)), int(max(devs)))
    return out


def main():
    sheet = Image.open(SHEET)
    h1, box = find_h1_baker(sheet)
    h1 = h1.resize((W, H), Image.LANCZOS)
    ours = Image.open(OURS).convert("RGBA").resize((W, H), Image.LANCZOS)
    h1.save("/tmp/h1_baker_680.png")

    m1 = metrics(h1, "H1")
    m2 = metrics(ours.convert("RGB"), "ours")
    for k in m1:
        print(f"{k:20s} H1={m1[k]}   ours={m2.get(k)}")
    print("H1 crop box in sheet:", box)

    # side by side on the dark ground
    pad, gap, cap = 46, 40, 56
    sheet_w = pad * 2 + W * 2 + gap
    sheet_h = pad * 2 + H + cap
    out = Image.new("RGB", (sheet_w, sheet_h), (38, 34, 29))
    d = ImageDraw.Draw(out)
    try:
        font = ImageFont.truetype("/downloads/ninocod-v3/ui-v2/fonts/inter-latin-400-normal.woff2", 26)
    except Exception:
        font = ImageFont.load_default()
    for i, (im, name) in enumerate([(h1, "H1  (target)"), (ours, "ours")]):
        x = pad + i * (W + gap)
        if im.mode == "RGBA":
            sil = Image.new("L", im.size, 0)
            sil.paste(im.split()[3], (0, 0))
            dark = Image.new("RGB", im.size, (12, 10, 8))
            wide = sil.filter(ImageFilter.GaussianBlur(52))
            mid = sil.filter(ImageFilter.GaussianBlur(22))
            out.paste(dark, (x, pad + 2), wide.point(lambda v: int(v * 0.55)))
            out.paste(dark, (x, pad + 2), mid.point(lambda v: int(v * 0.30)))
            out.paste(im.convert("RGB"), (x, pad), im.split()[3])
        else:
            out.paste(im.convert("RGB"), (x, pad))
        d.text((x, pad + H + 14), name, fill=(232, 223, 204), font=font)
    out.save(OUT)
    print("wrote", OUT, out.size)


if __name__ == "__main__":
    sys.exit(main())
