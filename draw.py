#!/usr/bin/env python3
"""Draw the front-page image for Thursday 3 December 2026.

Renders a newspaper front page (1024x1024 PNG) with six real stories
from the day, using only Pillow locally. The entry program (main.py)
ships the finished PNG; this script is the tool that drew it.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (31, 58, 95)
NAVY_DARK = (22, 42, 70)
RED = (163, 30, 34)
GOLD = (198, 158, 74)
GREY = (90, 90, 90)
RULE = (180, 172, 155)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines fitting max_w."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for word in words:
            trial = f"{cur} {word}".strip()
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, spacing=4):
    lines = wrap(draw, text, fnt, max_w)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def kicker(draw, x, y, text, color=RED):
    f = font(SANS_B, 24)
    draw.text((x, y), text.upper(), font=f, fill=color)
    return y + 32


def panel(draw, x, y, w, h, fill=(255, 255, 255)):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10,
                           fill=fill, outline=RULE, width=2)


def skyline_illustration(draw, x, y, w, h):
    """Kyiv skyline at dusk: dark buildings, smoke, drone dots."""
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=NAVY_DARK)
    # dusk sky band
    draw.rectangle([x, y, x + w, y + 46], fill=(58, 74, 110))
    # sun / moon
    draw.ellipse([x + w - 66, y + 14, x + w - 26, y + 54], fill=(232, 190, 110))
    # buildings
    import random
    rng = random.Random(7)
    bx = x + 12
    base = y + h - 14
    while bx < x + w - 30:
        bw = rng.randint(34, 64)
        bh = rng.randint(60, h - 70)
        draw.rectangle([bx, base - bh, bx + bw, base], fill=(16, 30, 52))
        # lit windows
        for wy in range(base - bh + 10, base - 10, 18):
            for wx in range(bx + 7, bx + bw - 7, 16):
                if rng.random() < 0.35:
                    draw.rectangle([wx, wy, wx + 6, wy + 8],
                                   fill=(240, 200, 110))
        bx += bw + 8
    # explosion star over a rooftop
    ex, ey = x + int(w * 0.42), y + 78
    for dx, dy, ln in [(0, -1, 34), (0, 1, 26), (-1, 0, 30), (1, 0, 30),
                       (-0.7, -0.7, 24), (0.7, -0.7, 24),
                       (-0.7, 0.7, 20), (0.7, 0.7, 20)]:
        draw.line([(ex, ey), (ex + dx * ln, ey + dy * ln)],
                  fill=(255, 170, 60), width=7)
    draw.ellipse([ex - 12, ey - 12, ex + 12, ey + 12], fill=(255, 210, 120))
    # smoke
    for cx, cy, r in [(ex - 46, ey - 52, 16), (ex - 18, ey - 74, 20),
                      (ex + 22, ey - 66, 15)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 120, 125))
    # drones: small crosses in the sky
    for dx, dy in [(x + 40, y + 30), (x + 120, y + 52), (x + w - 110, y + 80)]:
        draw.line([(dx - 8, dy), (dx + 8, dy)], fill=(230, 230, 230), width=3)
        draw.line([(dx, dy - 8), (dx, dy + 8)], fill=(230, 230, 230), width=3)


def capitol_icon(draw, x, y, w, h):
    """Simple US Capitol dome in navy."""
    draw.rectangle([x, y + h - 14, x + w, y + h], fill=NAVY)
    cx = x + w // 2
    # dome
    draw.pieslice([cx - 52, y + 6, cx + 52, y + 96], 180, 360, fill=NAVY)
    draw.rectangle([cx - 52, y + 50, cx + 52, y + h - 14], fill=NAVY)
    # columns
    for i in range(5):
        colx = x + 14 + i * ((w - 28) // 4)
        draw.rectangle([colx, y + h - 62, colx + 10, y + h - 14],
                       fill=(255, 255, 255))
    # flag on top
    draw.line([(cx, y + 6), (cx, y - 16)], fill=INK, width=3)
    draw.polygon([(cx, y - 16), (cx + 26, y - 10), (cx, y - 4)], fill=RED)


def flags_icon(draw, x, y, w, h):
    """Two meeting flags: China red, North Korea blue-white-red."""
    fw, fh = 56, 36
    fy = y + 8
    # China flag
    draw.rectangle([x, fy, x + fw, fy + fh], fill=(222, 41, 16))
    for sx, sy in [(x + 8, fy + 6), (x + 18, fy + 10), (x + 18, fy + 20),
                   (x + 8, fy + 24)]:
        draw.ellipse([sx, sy, sx + 5, sy + 5], fill=(255, 222, 0))
    draw.line([(x + fw // 2, fy), (x + fw // 2, y + h - 6)], fill=INK, width=3)
    # North Korea flag
    fx = x + w - fw
    draw.rectangle([fx, fy, fx + fw, fy + fh], fill=(255, 255, 255),
                   outline=INK, width=2)
    draw.rectangle([fx, fy, fx + fw, fy + 12], fill=(0, 60, 160))
    draw.rectangle([fx, fy + 24, fx + fw, fy + fh], fill=(0, 60, 160))
    draw.rectangle([fx, fy + 12, fx + fw, fy + 24], fill=(220, 30, 40))
    draw.ellipse([fx + 20, fy + 9, fx + 36, fy + 27], fill=(255, 255, 255))
    draw.ellipse([fx + 24, fy + 13, fx + 32, fy + 23], fill=(220, 30, 40))
    draw.line([(fx + fw // 2, fy), (fx + fw // 2, y + h - 6)], fill=INK, width=3)
    # handshake arc between poles
    draw.arc([x + 44, y + 52, x + w - 44, y + h + 4], 200, 340,
             fill=GOLD, width=5)


def candle_icon(draw, x, y, w, h):
    """A candle: remembrance for the Cape Town story."""
    cx = x + w // 2
    draw.ellipse([cx - 8, y + 8, cx + 8, y + 26], fill=(255, 170, 60))
    draw.ellipse([cx - 4, y + 13, cx + 4, y + 21], fill=(255, 220, 130))
    draw.rectangle([cx - 14, y + 30, cx + 14, y + h - 12], fill=(240, 240, 235),
                   outline=INK, width=2)
    draw.rectangle([cx - 20, y + h - 12, cx + 20, y + h - 4], fill=NAVY)


def island_icon(draw, x, y, w, h):
    """Green island with a red-cross ballot box."""
    draw.ellipse([x + 6, y + 26, x + w - 6, y + h - 6], fill=(46, 125, 70))
    draw.ellipse([x + 22, y + 12, x + w - 40, y + 44], fill=(90, 160, 95))
    # ballot box
    bx, by = x + w // 2 - 26, y + h - 52
    draw.rectangle([bx, by, bx + 52, by + 34], fill=(255, 255, 255),
                   outline=INK, width=2)
    draw.line([(bx + 8, by - 18), (bx + 44, by - 18)], fill=INK, width=3)
    draw.line([(bx + 16, by - 6), (bx + 26, by + 8)], fill=RED, width=4)
    draw.line([(bx + 26, by + 8), (bx + 42, by - 14)], fill=RED, width=4)


def chess_icon(draw, x, y, w, h):
    """Small chessboard with two kings."""
    s = max(8, min(17, h // 8))
    ox = x + (w - 8 * s) // 2
    oy = y + (h - 8 * s) // 2
    for r in range(8):
        for c in range(8):
            fill = (240, 230, 210) if (r + c) % 2 == 0 else INK
            draw.rectangle([ox + c * s, oy + r * s,
                            ox + (c + 1) * s, oy + (r + 1) * s], fill=fill)
    # white king on e1, black king on e8
    draw.ellipse([ox + 4 * s + 2, oy + 7 * s + 2, ox + 5 * s - 2, oy + 8 * s - 2],
                 fill=(255, 255, 255), outline=INK, width=2)
    draw.ellipse([ox + 4 * s + 2, oy + 2, ox + 5 * s - 2, oy + s - 2],
                 fill=INK, outline=(255, 255, 255), width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 118], fill=NAVY)
    title = font(SERIF_B, 62)
    d.text((512, 10), "THE WORLD IN ONE DAY", font=title, fill=(255, 255, 255),
           anchor="ma")
    date_f = font(SANS_B, 30)
    d.text((512, 76), "THURSDAY  3  DECEMBER  2026", font=date_f,
           fill=GOLD, anchor="ma")
    d.line([(0, 118), (W, 118)], fill=GOLD, width=5)
    d.text((512, 128), "Six stories from around the world, in one picture",
           font=font(SANS, 22), fill=GREY, anchor="ma")

    # ---- Lead story: Kyiv ----
    panel(d, 24, 164, 976, 252)
    skyline_illustration(d, 636, 180, 340, 220)
    x = 48
    y = kicker(d, x, 182, "Kyiv  ·  War in Ukraine")
    y = draw_wrapped(d, x, y, "Drones strike Kyiv —\nGerman embassy hit",
                     font(SERIF_B, 44), 560, INK, spacing=2)
    draw_wrapped(d, x, y + 8,
                 "Eight killed in the capital; 24 across\n"
                 "Ukraine in a day of strikes.",
                 font(SANS, 25), 560, INK, spacing=4)

    # ---- Row 2: two stories ----
    # Washington
    panel(d, 24, 432, 478, 208)
    capitol_icon(d, 356, 448, 128, 84)
    y = kicker(d, 48, 448, "Washington")
    y = draw_wrapped(d, 48, y, "Senate passes\nEpstein bill",
                     font(SERIF_B, 32), 300, INK, spacing=2)
    draw_wrapped(d, 48, y + 6,
                 "Unanimous vote sends it to\nTrump; House backed it 419–4.",
                 font(SANS, 24), 430, INK, spacing=3)
    # Beijing
    panel(d, 522, 432, 478, 208)
    flags_icon(d, 856, 448, 128, 84)
    y = kicker(d, 546, 448, "Beijing")
    y = draw_wrapped(d, 546, y, "Kim's Beijing\nvisit ends",
                     font(SERIF_B, 32), 300, INK, spacing=2)
    draw_wrapped(d, 546, y + 6,
                 "First state visit in 44 years;\ncloser ties pledged with Xi.",
                 font(SANS, 24), 430, INK, spacing=3)

    # ---- Row 3: three stories ----
    # Cape Town
    panel(d, 24, 656, 312, 296)
    candle_icon(d, 110, 666, 140, 92)
    y = kicker(d, 44, 764, "Cape Town")
    y = draw_wrapped(d, 44, y, "122 bodies in\nfraud probe",
                     font(SERIF_B, 28), 272, INK, spacing=2)
    draw_wrapped(d, 44, y + 6,
                 "Families were given false\ncremation papers, police say.",
                 font(SANS, 21), 272, INK, spacing=3)
    # Port Moresby
    panel(d, 356, 656, 312, 296)
    island_icon(d, 442, 666, 140, 92)
    y = kicker(d, 376, 764, "Port Moresby")
    y = draw_wrapped(d, 376, y, "PNG says no to\nBougainville",
                     font(SERIF_B, 28), 272, INK, spacing=2)
    draw_wrapped(d, 376, y + 6,
                 "Parliament votes 81–25;\nToroama vows to press on.",
                 font(SANS, 21), 272, INK, spacing=3)
    # Chess
    panel(d, 688, 656, 312, 296)
    chess_icon(d, 774, 666, 140, 92)
    y = kicker(d, 708, 764, "Chess")
    y = draw_wrapped(d, 708, y, "Gukesh draws\nGame 7",
                     font(SERIF_B, 28), 272, INK, spacing=2)
    draw_wrapped(d, 708, y + 6,
                 "World title fight stays level\nwith Sindarov.",
                 font(SANS, 21), 272, INK, spacing=3)

    # ---- Footer ----
    d.line([(24, 968), (1000, 968)], fill=RULE, width=2)
    d.text((512, 978),
           "Sources: BBC · Reuters · AP · AFP · RNZ · India Today",
           font=font(SANS, 19), fill=GREY, anchor="ma")

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
