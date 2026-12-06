#!/usr/bin/env python3
"""The row-4 card with no element on it: same cards sat.py draws for the
'colour subtle + shadow' row (card_i, cream rim, same size and border), laid out in one row.
"""
src = open("sat.py").read().split('ssheet("#d2b88a"')[0]
exec(src)

LF = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)


def empty_row(rim, out):
    sh = Image.new("RGB", (300 + 4 * (CW + 16), CH + 40), "#1a1a1d")
    d = ImageDraw.Draw(sh)
    d.text((14, CH // 2 - 30), "colour subtle", fill="#ddd", font=LF)
    d.text((14, CH // 2 + 4), "+ shadow", fill="#9a9aa0", font=LF)
    cards = render_svgs([card_i(c, 3 + 5 * i, rim, "light") for i, c in enumerate(COLS)])
    for i, card in enumerate(cards):
        sh.paste(card, (300 + i * (CW + 16), 20), card)
    sh.save(out)
    print(out, sh.size)


if __name__ == "__main__":
    empty_row("#f0e6cf", "/downloads/ninocod-row4-empty-cream.png")
    empty_row("#d2b88a", "/downloads/ninocod-row4-empty-kraft.png")
