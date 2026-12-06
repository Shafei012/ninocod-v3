# ninocod card package. Every card face drawn from the three approved references (2026-12-06):
#   66283679 client word card | 66287570 spymaster word card | 66288237 neutral spymaster | 66285215 answer card
# No bottom strip on any card. Nothing here touches the game: the game faces are updated separately.
#
# Output: /downloads/ninocod-cards-pkg/
#   flat/<card>.png            680x460 flat render, built by stacking the layers
#   layers/<card>/NN-*.png     one file per element, transparent 680x460
#   assets/                    paper, symbol art, the exact font files used
#   sheet.png, MANIFEST.txt, ninocod-cards.zip
import io, os, sys, json, math, random, shutil, subprocess, time, socket
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = "/downloads/ninocod-v3"
UI   = f"{ROOT}/ui-v2"
OUT  = "/downloads/ninocod-cards-pkg"
W, H = 680, 460
FONT_SRC = {"Cormorant Garamond": f"{UI}/themes/engraver/fonts/cormorant-latin-700.woff2",
            "Noto Naskh Arabic":  f"{UI}/themes/engraver/fonts/naskh-arabic-700.woff2"}
SYM_SRC = f"{UI}/themes/engraver/cards"

CREAM_EDGE = "#f1e6d4"
FIELD = {"red": "#7b1f27", "blue": "#34506f", "black": "#141416", "cream": "#e8dcc0"}
INK_DARK  = "#362914"
INK_LIGHT = "#f2e6cf"
RULE_ON_CREAM = "#c9b591"
RULE_ON_FIELD = "rgba(242,230,207,.62)"

BORDER_X, BORDER_Y = 0.032*W, 0.038*H
RULE_Y1, RULE_Y2 = 0.337*H, 0.663*H
RULE_X1, RULE_X2 = 0.268*W, 0.756*W
DOT_X1, DOT_X2   = 0.235*W, 0.775*W
DOT_R = 3.6
FS_LATIN, FS_ARABIC = 0.118*W, 0.099*W
SYM_H, SYM_W = 0.56*H, 0.70*W

CARDS = [
 dict(name="word-client-en",   kind="word",   field="cream", word="BAKER",     ar=False, label="client word card - English"),
 dict(name="word-client-ar",   kind="word",   field="cream", word="أسطرلاب",   ar=True,  label="client word card - Arabic"),
 dict(name="word-spy-red",     kind="word",   field="red",   word="TORCH",     ar=False, label="spymaster word card - red"),
 dict(name="word-spy-blue",    kind="word",   field="blue",  word="SAXOPHONE", ar=False, label="spymaster word card - blue"),
 dict(name="word-spy-black",   kind="word",   field="black", word="BAKER",     ar=False, label="spymaster word card - black"),
 dict(name="word-spy-neutral", kind="word",   field="cream", word="SAXOPHONE", ar=False, label="spymaster word card - neutral"),
 dict(name="answer-red",       kind="answer", field="red",   symbol="watch",     label="answer card - red"),
 dict(name="answer-blue",      kind="answer", field="blue",  symbol="key",       label="answer card - blue"),
 dict(name="answer-black",     kind="answer", field="black", symbol="raven",     label="answer card - black"),
 dict(name="answer-neutral",   kind="answer", field="cream", symbol="hourglass", label="answer card - neutral"),
]

def wavy(x, y, w, h, r, amp, seed):
    rnd = random.Random(seed)
    fr = [rnd.uniform(0.7, 1.1), rnd.uniform(1.5, 2.1), rnd.uniform(2.8, 3.4), rnd.uniform(4.0, 4.6)]
    ph = [rnd.uniform(0, 6.28) for _ in range(4)]
    wt = [1, .45, .22, .1]
    def noise(q): return sum(wt[k]*math.sin(fr[k]*q+ph[k]) for k in range(4))
    pts = []; per = 2*(w+h)-8*r+2*math.pi*r; steps = 420
    for i in range(steps):
        d = per*i/steps; k = None
        for seg in ((w-2*r, 't'), (math.pi*r/2, 'a1'), (h-2*r, 'r'), (math.pi*r/2, 'a2'),
                    (w-2*r, 'b'), (math.pi*r/2, 'a3'), (h-2*r, 'l'), (math.pi*r/2, 'a4')):
            if d <= seg[0]: k = seg[1]; break
            d -= seg[0]
        if k == 't':   px = x+r+d;     py = y;       nx, ny = 0, -1
        elif k == 'b': px = x+w-r-d;   py = y+h;     nx, ny = 0, 1
        elif k == 'l': px = x;         py = y+h-r-d; nx, ny = -1, 0
        elif k == 'r': px = x+w;       py = y+r+d;   nx, ny = 1, 0
        else:
            if k == 'a1': cx, cy, a0 = x+w-r, y+r,   -math.pi/2
            if k == 'a2': cx, cy, a0 = x+w-r, y+h-r, 0
            if k == 'a3': cx, cy, a0 = x+r,   y+h-r, math.pi/2
            if k == 'a4': cx, cy, a0 = x+r,   y+r,   math.pi
            ang = a0 + d/r; px = cx+r*math.cos(ang); py = cy+r*math.sin(ang); nx, ny = math.cos(ang), math.sin(ang)
        n = noise((px+py)*0.09)
        pts.append((px+nx*amp*n, py+ny*amp*n))
    return f"M{pts[0][0]:.2f},{pts[0][1]:.2f}" + "".join(f"L{a:.2f},{b:.2f}" for a, b in pts[1:]) + "Z"

def specks(seed, x0, y0, x1, y1, n, avoid):
    rnd = random.Random(seed); out = []
    for _ in range(n):
        for _t in range(40):
            px = rnd.uniform(x0, x1); py = rnd.uniform(y0, y1)
            if avoid and avoid[0] < px < avoid[2] and avoid[1] < py < avoid[3]:
                continue
            break
        out.append((px, py, rnd.uniform(1.0, 2.4)))
    return out

def crease_paths(seed, x0, y0, x1, y1):
    rnd = random.Random(seed+7); out = []
    for _ in range(2):
        cx = rnd.uniform(x0, x1); cy = rnd.uniform(y0, y1); r = rnd.uniform(28, 52)
        a0 = rnd.uniform(0, 6.28); a1 = a0 + rnd.uniform(.6, 1.5)
        p0 = (cx+r*math.cos(a0), cy+r*math.sin(a0)); p1 = (cx+r*math.cos(a1), cy+r*math.sin(a1))
        mx = (p0[0]+p1[0])/2 + rnd.uniform(-40, 40); my = (p0[1]+p1[1])/2 + rnd.uniform(-40, 40)
        out.append(f"M{p0[0]:.1f},{p0[1]:.1f} Q{mx:.1f},{my:.1f} {p1[0]:.1f},{p1[1]:.1f}")
    return out

LAYERS = ["01-shadow", "02-border", "03-field", "04-notes", "05-rules", "06-dots", "07-symbol", "08-word"]

def geom(seed):
    ox, oy = 6, 6; ow, oh = W-12, H-12
    outer = wavy(ox, oy, ow, oh, 62, 2.1, seed)
    ix, iy = ox+BORDER_X, oy+BORDER_Y
    iw, ih = ow-2*BORDER_X, oh-2*BORDER_Y
    inner = wavy(ix, iy, iw, ih, 48, 1.5, seed+3)
    return dict(outer=outer, inner=inner, ix=ix, iy=iy, iw=iw, ih=ih)

def layer_svg(card, layer):
    g = geom(card["seed"]); seed = card["seed"]
    on_paper = card["field"] == "cream"
    fill = FIELD[card["field"]]
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<defs><filter id="sh" x="-20%" y="-20%" width="140%" height="150%">'
            f'<feDropShadow dx="0" dy="7" stdDeviation="9" flood-color="#000" flood-opacity=".45"/></filter>'
            f'<filter id="gs" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" '
            f'baseFrequency=".9" numOctaves="3" seed="{seed}"/><feColorMatrix type="saturate" values="0"/>'
            f'<feComponentTransfer><feFuncA type="linear" slope=".055"/></feComponentTransfer></filter>'
            f'<clipPath id="cp"><path d="{g["inner"]}"/></clipPath>'
            f'<radialGradient id="vig" cx="50%" cy="48%" r="72%">'
            f'<stop offset="55%" stop-color="#000" stop-opacity="0"/>'
            f'<stop offset="100%" stop-color="#000" stop-opacity=".22"/></radialGradient></defs>')
    body = ""
    if layer == "01-shadow":
        body = f'<path d="{g["outer"]}" fill="#000" opacity=".45" filter="url(#sh)"/>'
    elif layer == "02-border":
        body = (f'<path d="{g["outer"]}" fill="{CREAM_EDGE}"/>'
                f'<path d="{g["outer"]}" fill="none" stroke="#c9b591" stroke-width="1.1" opacity=".55"/>')
    elif layer == "03-field":
        if on_paper:
            body = (f'<g clip-path="url(#cp)"><image href="assets/paper-cream.webp" x="{g["ix"]:.1f}" y="{g["iy"]:.1f}" '
                    f'width="{g["iw"]:.1f}" height="{g["ih"]:.1f}" preserveAspectRatio="xMidYMid slice"/></g>')
        else:
            body = (f'<g clip-path="url(#cp)"><rect x="{g["ix"]:.1f}" y="{g["iy"]:.1f}" width="{g["iw"]:.1f}" '
                    f'height="{g["ih"]:.1f}" fill="{fill}"/>'
                    f'<rect x="{g["ix"]:.1f}" y="{g["iy"]:.1f}" width="{g["iw"]:.1f}" height="{g["ih"]:.1f}" '
                    f'filter="url(#gs)" opacity=".55"/>'
                    f'<rect x="{g["ix"]:.1f}" y="{g["iy"]:.1f}" width="{g["iw"]:.1f}" height="{g["ih"]:.1f}" '
                    f'fill="url(#vig)"/></g>')
    elif layer == "04-notes":
        c = ("#8a7048", ".05") if on_paper else ("#ffffff", ".03")
        s = ("#7a6242", ".16") if on_paper else ("#ffffff", ".12")
        avoid = (g["ix"]+0.20*W, RULE_Y1-30, g["ix"]+0.80*W, RULE_Y2+30)
        parts = []
        for d in crease_paths(seed, g["ix"]+30, g["iy"]+20, g["ix"]+g["iw"]-30, g["iy"]+g["ih"]-20):
            parts.append(f'<path d="{d}" fill="none" stroke="{c[0]}" stroke-width="1.6" opacity="{c[1]}"/>')
        for px, py, r in specks(seed, g["ix"]+16, g["iy"]+14, g["ix"]+g["iw"]-16, g["iy"]+g["ih"]-14, 11, avoid):
            parts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r:.1f}" fill="{s[0]}" opacity="{s[1]}"/>')
        body = "".join(parts)
    elif layer == "05-rules":
        rc = RULE_ON_CREAM if on_paper else RULE_ON_FIELD
        if card["kind"] == "word":
            body = "".join(f'<path d="M{RULE_X1:.1f} {y:.1f} H{RULE_X2:.1f}" stroke="{rc}" stroke-width="1.2" fill="none"/>'
                           for y in (RULE_Y1, RULE_Y2))
    elif layer == "06-dots":
        rc = RULE_ON_CREAM if on_paper else RULE_ON_FIELD
        if card["kind"] == "word":
            body = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{DOT_R}" fill="{rc}"/>'
                           for y in (RULE_Y1, RULE_Y2) for x in (DOT_X1, DOT_X2))
    elif layer == "07-symbol":
        if card["kind"] == "answer":
            sw, sh = card["sym_size"]
            body = (f'<image href="assets/symbols/sym-{card["symbol"]}.webp" x="{(W-sw)/2:.1f}" y="{(H-sh)/2:.1f}" '
                    f'width="{sw:.1f}" height="{sh:.1f}" preserveAspectRatio="xMidYMid meet"/>')
    elif layer == "08-word":
        if card["kind"] == "word":
            fs = FS_ARABIC if card["ar"] else FS_LATIN
            fam = "'Noto Naskh Arabic',serif" if card["ar"] else "'Cormorant Garamond',serif"
            ink = INK_DARK if on_paper else INK_LIGHT
            ls = "0" if card["ar"] else "1.6"
            body = (f'<text id="w" x="{W/2:.1f}" y="{(RULE_Y1+RULE_Y2)/2:.1f}" text-anchor="middle" '
                    f'dominant-baseline="central" font-family="{fam}" font-weight="700" font-size="{fs:.1f}" '
                    f'letter-spacing="{ls}" fill="{ink}" direction="{"rtl" if card["ar"] else "ltr"}">{card["word"]}</text>')
    return head + body + "</svg>"

def render_layer(pg, card, layer):
    fonts = "".join(f"@font-face{{font-family:'{n}';src:url('assets/fonts/{os.path.basename(p)}') format('woff2');font-weight:700}}"
                    for n, p in FONT_SRC.items())
    svg = layer_svg(card, layer)
    html = (f"<!doctype html><meta charset='utf-8'><style>{fonts}"
            f"html,body{{margin:0;padding:0;background:transparent}}svg{{display:block}}</style>{svg}")
    hp = f"{OUT}/_render.html"
    open(hp, "w", encoding="utf-8").write(html)
    pg.goto(f"file://{hp}?v={time.time()}", wait_until="load")
    pg.wait_for_timeout(120)
    if layer == "08-word":
        pg.evaluate("""()=>{const t=document.getElementById('w'); if(!t) return;
          const bb=t.getBBox(); const target=(0.337*460+0.663*460)/2;
          const dy=target-(bb.y+bb.height/2);
          t.setAttribute('y',(parseFloat(t.getAttribute('y'))+dy).toFixed(2));}""")
        pg.wait_for_timeout(60)
    png = pg.screenshot(omit_background=True)
    return Image.open(io.BytesIO(png)).convert("RGBA")

def build_paper():
    src = open(f"{ROOT}/cardfx/mkpaper_ui.py").read()
    src = src.split('strip = ns')[0] + src.split('# paper bump exactly as paperSym.py')[1]
    src = src.replace('svg = card_i("cream", 3, "#f0e6cf", \'light\').replace("</svg>", STRIP+"</svg>", 1)',
                      'svg = card_i("cream", 3, "#f0e6cf", \'light\')')
    src = src.replace('out = "/downloads/ninocod-v3/ui-v2/themes/engraver/cards/paper-cream.webp"',
                      f'out = "{OUT}/assets/paper-cream.webp"')
    src = src.replace("im = softlight(im, .9)", "im = softlight(im, .35)")
    src = "import os\nos.chdir('" + ROOT + "/cardfx')\n" + src
    exec(compile(src, "mkpaper_ui", "exec"), {"__name__": "__main__"})
    # warm the paper to the client reference (sampled 237,217,183 vs the plate's 226,214,185)
    pp = f"{OUT}/assets/paper-cream.webp"
    im = Image.open(pp).convert("RGB")
    a = np.asarray(im).astype(np.float32)
    a[..., 0] *= 237.3/225.6; a[..., 1] *= 217.5/214.1; a[..., 2] *= 183.0/185.5
    Image.fromarray(np.clip(a, 0, 255).astype("uint8")).save(pp, "WEBP", quality=92, method=6)

if __name__ == "__main__":
    for d in ("flat", "layers", "assets/fonts", "assets/symbols"):
        os.makedirs(f"{OUT}/{d}", exist_ok=True)
    for p in FONT_SRC.values():
        shutil.copy(p, f"{OUT}/assets/fonts/{os.path.basename(p)}")
    for c in CARDS:
        if c.get("symbol"):
            shutil.copy(f"{SYM_SRC}/sym-{c['symbol']}.webp", f"{OUT}/assets/symbols/sym-{c['symbol']}.webp")
    build_paper()
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True, args=["--allow-file-access-from-files"])
        ctx = b.new_context(viewport={"width": W, "height": H}, device_scale_factor=1)
        pg = ctx.new_page()
        for i, c in enumerate(CARDS):
            c["seed"] = i*13 + 5
            if c.get("symbol"):
                sw0, sh0 = Image.open(f"{OUT}/assets/symbols/sym-{c['symbol']}.webp").size
                k = min(SYM_H/sh0, SYM_W/sw0)
                c["sym_size"] = (sw0*k, sh0*k)
            os.makedirs(f"{OUT}/layers/{c['name']}", exist_ok=True)
            flat = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            for layer in LAYERS:
                img = render_layer(pg, c, layer)
                img.save(f"{OUT}/layers/{c['name']}/{layer}.png")
                flat = Image.alpha_composite(flat, img)
            flat.convert("RGB").save(f"{OUT}/flat/{c['name']}.png")
            print("card", c["name"])
        b.close()
    os.remove(f"{OUT}/_render.html")
    print("done")
