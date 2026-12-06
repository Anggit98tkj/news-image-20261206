#!/usr/bin/env python3
"""Draw the news-image-20261206 front page: Sunday 6 December 2026.

Build-time script only. It renders entry.png (1024x1024) from flat shapes
and DejaVu text with Pillow. The entry program itself (main.py) only copies
the finished image, so the graded run needs no network and no Pillow.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

PAPER = (246, 241, 229)
INK = (25, 25, 25)
RED = (168, 35, 26)
BLUE = (32, 69, 107)
MUTED = (85, 85, 85)
RULE = (25, 25, 25)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)  # noqa: E731
SERIF = lambda s: font("DejaVuSerif.ttf", s)  # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)  # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)  # noqa: E731


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap, returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill=INK, gap=4):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + gap
    return y


def rule(draw, x0, y, x1, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def starburst(draw, cx, cy, r_out, r_in, points, fill):
    pts = []
    for i in range(points * 2):
        ang = math.pi * i / points - math.pi / 2
        r = r_out if i % 2 == 0 else r_in
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, fill=fill)


# ---------------------------------------------------------------- lead art
def draw_lead_art(draw, x0, y0, x1, y1):
    """Night strike on a chemical plant: dark sky, factory, explosion."""
    draw.rectangle([x0, y0, x1, y1], fill=(22, 35, 61))
    for sx, sy in [(x0 + 30, y0 + 24), (x0 + 120, y0 + 60), (x0 + 260, y0 + 30),
                   (x0 + 330, y0 + 80), (x0 + 200, y0 + 110), (x0 + 60, y0 + 130)]:
        draw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(220, 220, 220))
    gy = y1 - 70
    draw.rectangle([x0, gy, x1, y1], fill=(13, 21, 38))
    # factory blocks and chimneys
    draw.rectangle([x0 + 40, gy - 34, x0 + 170, gy], fill=(8, 12, 24))
    draw.rectangle([x0 + 190, gy - 52, x0 + 300, gy], fill=(8, 12, 24))
    draw.rectangle([x0 + 120, gy - 78, x0 + 132, gy - 34], fill=(8, 12, 24))
    draw.rectangle([x0 + 240, gy - 92, x0 + 254, gy - 52], fill=(8, 12, 24))
    for wx in range(x0 + 52, x0 + 168, 24):
        draw.rectangle([wx, gy - 24, wx + 10, gy - 12], fill=(255, 190, 60))
    # explosion above the plant, with smoke rising from the roof behind it
    ex, ey = x0 + 300, y0 + 78
    for ox, oy, r in [(ex - 88, ey + 44, 18), (ex - 58, ey + 30, 13)]:
        draw.ellipse([ox - r, oy - r, ox + r, oy + r], fill=(110, 110, 110))
    starburst(draw, ex, ey, 62, 26, 12, (217, 79, 30))
    starburst(draw, ex, ey, 44, 18, 12, (245, 154, 27))
    starburst(draw, ex, ey, 26, 11, 12, (255, 207, 61))
    draw.text((x0 + 12, y1 - 24), "TVER REGION, RUSSIA  •  OVERNIGHT",
              font=SANS_B(13), fill=(200, 200, 200))


# ---------------------------------------------------------------- grid art
def draw_satellite(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=(16, 29, 51))
    for sx, sy in [(x0 + 18, y0 + 16), (x0 + 60, y0 + 40), (x0 + 130, y0 + 20),
                   (x0 + 100, y0 + 70), (x0 + 40, y0 + 90)]:
        draw.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(255, 255, 255))
    # dashed arc: ground missile climbing to the satellite
    for t in range(0, 101, 6):
        px = x0 + 12 + (x1 - x0 - 30) * t / 100
        py = y1 - 14 - (y1 - y0 - 70) * (t / 100) ** 1.6
        draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(255, 207, 61))
    # missile at the low end of the arc
    draw.polygon([(x0 + 12, y1 - 10), (x0 + 22, y1 - 26), (x0 + 30, y1 - 8)],
                 fill=(230, 230, 230))
    # satellite
    sx, sy = x0 + 92, y0 + 34
    draw.rectangle([sx - 34, sy - 8, sx - 8, sy + 8], fill=(52, 110, 180))
    draw.rectangle([sx + 8, sy - 8, sx + 34, sy + 8], fill=(52, 110, 180))
    draw.rectangle([sx - 8, sy - 12, sx + 8, sy + 12], fill=(200, 200, 200))
    draw.rectangle([sx - 3, sy - 18, sx + 3, sy - 12], fill=(200, 200, 200))


def draw_storm(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=(201, 212, 221))
    for cx, cy, r in [(x0 + 40, y0 + 34, 26), (x0 + 78, y0 + 24, 30),
                      (x0 + 116, y0 + 36, 24)]:
        draw.ellipse([cx - r, cy - r * 0.7, cx + r, cy + r * 0.7], fill=(90, 107, 122))
    for rx in range(x0 + 16, x1 - 8, 18):
        draw.line([(rx, y0 + 78), (rx - 6, y0 + 104)], fill=(60, 110, 160), width=3)
    gy = y1 - 34
    draw.rectangle([x0, gy, x1, y1], fill=(184, 154, 106))
    for tx in (x0 + 26, x0 + 82):
        draw.polygon([(tx, gy - 30), (tx + 22, gy), (tx - 22, gy)], fill=(201, 138, 75))
        draw.polygon([(tx, gy - 30), (tx + 22, gy), (tx, gy)], fill=(138, 90, 43))


def draw_boat(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=(30, 95, 138))
    for wy in (y0 + 118, y0 + 140, y0 + 160):
        for wx in range(x0 + 6, x1 - 6, 34):
            draw.arc([wx, wy, wx + 30, wy + 16], 180, 360, fill=(255, 255, 255), width=3)
    bx, by = x0 + 62, y0 + 96
    draw.polygon([(bx - 34, by), (bx + 34, by), (bx + 24, by + 16), (bx - 24, by + 16)],
                 fill=(120, 72, 32))
    draw.polygon([(bx - 2, by - 44), (bx - 2, by - 4), (bx + 26, by - 4)], fill=(240, 240, 240))
    draw.line([(bx, by - 48), (bx, by)], fill=(60, 40, 20), width=3)


def draw_heat(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=(242, 183, 5))
    draw.ellipse([x0 + 66, y0 + 22, x0 + 126, y0 + 82], fill=(232, 99, 44))
    for i in range(12):
        ang = math.pi * 2 * i / 12
        x = x0 + 96 + 44 * math.cos(ang)
        yy = y0 + 52 + 44 * math.sin(ang)
        draw.line([(x0 + 96 + 34 * math.cos(ang), y0 + 52 + 34 * math.sin(ang)),
                   (x, yy)], fill=(232, 99, 44), width=4)
    gy = y1 - 44
    draw.rectangle([x0, gy, x1, y1], fill=(198, 90, 46))
    draw.rectangle([x0 + 18, y0 + 96, x0 + 30, y1 - 18], fill=(255, 255, 255))
    draw.rectangle([x0 + 20, y0 + 122, x0 + 28, y1 - 22], fill=(200, 40, 30))
    draw.ellipse([x0 + 12, y1 - 34, x0 + 36, y1 - 10], fill=(200, 40, 30))
    draw.text((x0 + 44, y1 - 32), "40°C", font=SANS_B(20), fill=(255, 255, 255))


def draw_chart(draw, x0, y0, x1, y1):
    pts = [(x0 + 10 + i * (x1 - x0 - 20) / 6,
            y0 + 14 + (y1 - y0 - 28) * v) for i, v in
           enumerate([0.05, 0.18, 0.12, 0.45, 0.38, 0.72, 0.95])]
    draw.line(pts, fill=(168, 35, 26), width=4, joint="curve")
    for px, py in pts:
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(168, 35, 26))
    draw.line([(x0, y1 - 8), (x1, y1 - 8)], fill=MUTED, width=1)


# ------------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # frame
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=4)
    d.rectangle([18, 18, W - 19, H - 19], outline=INK, width=1)

    # masthead
    title = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(title, font=SERIF_B(56))) / 2, 34),
           title, font=SERIF_B(56), fill=INK)
    rule(d, 34, 108, W - 34, 3)
    date = "SUNDAY 6 DECEMBER 2026"
    d.text(((W - d.textlength(date, font=SANS_B(36))) / 2, 118),
           date, font=SANS_B(36), fill=RED)
    sub = "Six stories that defined the day  •  Reported Sunday 6 December 2026"
    d.text(((W - d.textlength(sub, font=SANS(16))) / 2, 162),
           sub, font=SANS(16), fill=MUTED)
    rule(d, 34, 192, W - 34, 2)

    # ---- lead story
    ly = 206
    d.text((34, ly), "WAR IN EUROPE  •  LEAD", font=SANS_B(16), fill=RED)
    head = wrap(d, "Ukraine hits Russian missile-fuel plant",
                SERIF_B(36), 520)
    y = text_block(d, 34, ly + 28, head, SERIF_B(36), gap=2)
    summ = wrap(d, "Missiles and drones struck the Redkino chemical "
                   "plant in Tver overnight, Kyiv says. The plant "
                   "makes cruise-missile fuel and additives for "
                   "aviation kerosene.",
                SANS(18), 520)
    text_block(d, 34, y + 8, summ, SANS(18), gap=4)
    draw_lead_art(d, 580, ly + 6, 990, ly + 224)
    rule(d, 34, ly + 238, W - 34, 2)

    # ---- 2x2 grid
    cells = [
        ("CHINA  •  DEFENCE", "Satellite shot at a missile",
         "Reuters: China used a satellite in orbit to try to "
         "intercept a ground-fired missile in a late-October test.",
         draw_satellite),
        ("GAZA  •  WEATHER", "Gaza braces for another storm",
         "Earlier storms hit 220,000 people and wrecked 103,000 "
         "tents. A new storm is on its way.",
         draw_storm),
        ("MIGRATION  •  AFRICA", "23 die as boat sinks off Tunisia",
         "A boat carrying African migrants capsized in the "
         "Mediterranean crossing. At least 23 people died.",
         draw_boat),
        ("CLIMATE  •  AUSTRALIA", "Australia swelters past 40°C",
         "A heatwave grips the south-east on Sunday, with fire "
         "warnings out as temperatures soar.",
         draw_heat),
    ]
    gx, gy = 34, 470
    cw, ch, gap = 472, 176, 14
    for i, (kick, head, summ, art) in enumerate(cells):
        cx = gx + (i % 2) * (cw + gap)
        cy = gy + (i // 2) * (ch + gap)
        art(d, cx, cy, cx + 150, cy + ch)
        tx = cx + 164
        d.text((tx, cy + 2), kick, font=SANS_B(13), fill=RED)
        hh = wrap(d, head, SERIF_B(22), cw - 164)
        yy = text_block(d, tx, cy + 24, hh, SERIF_B(22), gap=1)
        ss = wrap(d, summ, SANS(15), cw - 164)
        text_block(d, tx, yy + 4, ss, SANS(15), gap=2)

    # ---- markets strip
    my = 852
    d.rectangle([34, my, W - 34, my + 78], fill=(226, 232, 238))
    d.text((50, my + 10), "MARKETS", font=SANS_B(14), fill=RED)
    d.text((50, my + 30), "Bitcoin below $42,000",
           font=SERIF_B(28), fill=INK)
    d.text((50, my + 60), "First time in three years as crypto slides.",
           font=SANS(15), fill=MUTED)
    draw_chart(d, 700, my + 10, 980, my + 68)

    # ---- footer
    rule(d, 34, 946, W - 34, 2)
    foot = wrap(d, "ALSO TODAY:  Trump names Mike Waltz White House press "
                   "secretary  •  Pakistan: gunmen killed after eight die "
                   "in mine attack  •  US stocks to trade 23 hours a day",
                SANS_B(14), W - 68)
    text_block(d, 34, 956, foot, SANS_B(14), gap=2)

    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
