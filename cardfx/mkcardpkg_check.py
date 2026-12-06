# ninocod card package: labelled sheet, MANIFEST, pixel checks, zip.
# run after cardfx/mkcardpkg.py. Checks every flat card against its reference and prints PASS/FAIL.
import os, json, zipfile
from PIL import Image, ImageDraw, ImageFont
import numpy as np

OUT = "/downloads/ninocod-cards-pkg"
W, H = 680, 460
FIELD = {"red": (123, 31, 39), "blue": (52, 80, 111), "black": (20, 20, 22), "cream": (232, 220, 192)}

CARDS = [
 ("word-client-en",   "client word card - English",  "word",   "cream", "BAKER",     "66283679"),
 ("word-client-ar",   "client word card - Arabic",   "word",   "cream", "أسطرلاب",   "66283679"),
 ("word-spy-red",     "spymaster word card - red",   "word",   "red",   "TORCH",     "66287570"),
 ("word-spy-blue",    "spymaster word card - blue",  "word",   "blue",  "SAXOPHONE", "66287570"),
 ("word-spy-black",   "spymaster word card - black", "word",   "black", "BAKER",     "66287570"),
 ("word-spy-neutral", "spymaster word card - neutral","word",  "cream", "SAXOPHONE", "66288237"),
 ("answer-red",       "answer card - red",           "answer", "red",   "watch",     "66285215"),
 ("answer-blue",      "answer card - blue",          "answer", "blue",  "key",       "66285215"),
 ("answer-black",     "answer card - black",         "answer", "black", "raven",     "66285215"),
 ("answer-neutral",   "answer card - neutral",       "answer", "cream", "hourglass", "66285215"),
]

def px(a, x, y):
    return tuple(int(v) for v in a[int(y), int(x)])

def check(name, kind, field):
    im = Image.open(f"{OUT}/flat/{name}.png").convert("RGB")
    a = np.asarray(im).astype(int)
    fails, notes = [], []
    if im.size != (W, H):
        fails.append(f"size {im.size}")
    # 1. field colour at a safe spot (left of the word, inside the field)
    got = px(a, 0.16*W, 0.52*H)
    want = FIELD[field]
    d = max(abs(got[i]-want[i]) for i in range(3))
    notes.append(f"field {got} vs {want} dmax={d}")
    if d > 26:
        fails.append(f"field colour off by {d}")
    # 2. no bottom strip: the band at 0.80-0.92 H must match the field, not a second material
    band = a[int(0.80*H):int(0.92*H), int(0.15*W):int(0.85*W)].reshape(-1, 3)
    med = np.median(band, axis=0)
    dm = max(abs(med[i]-want[i]) for i in range(3))
    notes.append(f"bottom band median {tuple(med.astype(int))} dmax={dm:.0f}")
    if dm > 30:
        fails.append(f"bottom strip: band median off by {dm:.0f}")
    # 3. rules present (rows near 0.337 H and 0.663 H differ from the field between x 0.30-0.70 W)
    for yy in (0.337*H, 0.663*H):
        row = a[int(yy)-1:int(yy)+2, int(0.32*W):int(0.70*W)].reshape(-1, 3).mean(axis=0)
        base = a[int(yy)-14:int(yy)-8, int(0.32*W):int(0.70*W)].reshape(-1, 3).mean(axis=0)
        diff = float(np.abs(row-base).max())
        if kind == "word":
            notes.append(f"rule y={yy:.0f} diff {diff:.0f}")
            if diff < 12:
                fails.append(f"rule missing at y={yy:.0f}")
        else:
            notes.append(f"answer card: no rule expected (diff {diff:.0f})")
    # 4. dots present at the rule ends
    if kind == "word":
        for xx in (0.235*W, 0.775*W):
            p = a[int(0.337*H)-3:int(0.337*H)+4, int(xx)-3:int(xx)+4].reshape(-1, 3).mean(axis=0)
            base = a[int(0.337*H)-3:int(0.337*H)+4, int(xx)+14:int(xx)+22].reshape(-1, 3).mean(axis=0)
            diff = float(np.abs(p-base).max())
            notes.append(f"dot x={xx:.0f} diff {diff:.0f}")
            if diff < 8:
                fails.append(f"dot missing at x={xx:.0f}")
    # 5. word ink present and contrasts with the field
    if kind == "word":
        reg = a[int(0.40*H):int(0.60*H), int(0.28*W):int(0.72*W)].reshape(-1, 3)
        lum = reg.mean(axis=1)
        dark, light = np.percentile(lum, 2), np.percentile(lum, 98)
        contrast = light-dark
        notes.append(f"word ink contrast {contrast:.0f} (dark {dark:.0f} light {light:.0f})")
        if contrast < 60:
            fails.append("word ink does not contrast")
    # 6. answer cards: silver symbol present and centred
    if kind == "answer":
        inner = a[int(0.14*H):int(0.86*H), int(0.10*W):int(0.90*W)]
        lum = inner.mean(axis=2)
        mask = lum > 120
        if mask.sum() < 800:
            fails.append("symbol missing")
        else:
            ys, xs = np.where(mask)
            cy = (ys.min()+ys.max())/2 + 0.14*H
            cx = (xs.min()+xs.max())/2 + 0.10*W
            notes.append(f"symbol bbox h%={100*(ys.max()-ys.min())/H:.0f} w%={100*(xs.max()-xs.min())/W:.0f} centre=({cx:.0f},{cy:.0f})")
            if abs(cx-W/2) > 0.10*W or abs(cy-H/2) > 0.10*H:
                fails.append("symbol off centre")
    # 7. cream border at the very edge
    edge = px(a, W/2, 12)
    notes.append(f"edge {edge}")
    if max(abs(edge[i]-FIELD["cream"][i]) for i in range(3)) > 40:
        fails.append("cream border missing at the edge")
    return fails, notes

def sheet():
    cols, tw, th = 2, 680, 460
    pad, lab = 24, 62
    rows = (len(CARDS)+cols-1)//cols
    sh = Image.new("RGB", (cols*(tw+pad)+pad, rows*(th+lab+pad)+pad), (16, 16, 18))
    d = ImageDraw.Draw(sh)
    try:
        f1 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
        f2 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
    except Exception:
        f1 = f2 = ImageFont.load_default()
    for i, (name, label, kind, field, word, msg) in enumerate(CARDS):
        x = pad + (i % cols)*(tw+pad); y = pad + (i//cols)*(th+lab+pad)
        d.text((x, y), f"{i+1}. {label}", fill=(240, 232, 214), font=f1)
        d.text((x, y+30), f"{name}.png   ·   reference {msg}", fill=(150, 148, 140), font=f2)
        sh.paste(Image.open(f"{OUT}/flat/{name}.png").convert("RGB"), (x, y+lab))
    sh.save(f"{OUT}/sheet.png")
    return sh.size

if __name__ == "__main__":
    report = {}
    for name, label, kind, field, word, msg in CARDS:
        fails, notes = check(name, kind, field)
        report[name] = {"fails": fails, "notes": notes}
        print(("PASS " if not fails else "FAIL ") + name + ("" if not fails else "  -> " + "; ".join(fails)))
        for n in notes:
            print("     " + n)
    print("sheet", sheet())
    ok = all(not v["fails"] for v in report.values())
    print("ALL PASS" if ok else "SOME FAILED")
    json.dump(report, open(f"{OUT}/checks.json", "w"), ensure_ascii=False, indent=1)
