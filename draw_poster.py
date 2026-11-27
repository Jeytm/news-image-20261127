#!/usr/bin/env python3
"""Draw the news poster for Friday, 27 November 2026.

'The World in One Day' — a one-day world-news front page, drawn entirely
with Pillow primitives (no photos, no downloaded assets). Every story on it
happened, or was first reported, on 27 November 2026, corroborated across
two or more news sources (Reuters, CNN, WSJ, AP, 10 Things, One Turn).

Lead: an Iranian drone attack on Kuwait kills two Italian technicians.
Also: Trump tells Putin to pull back; the EU summit stalls; Ebola in
Congo passes 12,000 cases; Thanksgiving storms black out 800,000 in the US.

Output: entry.png beside this file, 1024x1024, target 300-450 KB.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1024, 1024
OUT = "entry.png"

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, width, draw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def vgrad(draw, box, top, bottom):
    x0, y0, x1, y1 = box
    n = max(1, y1 - y0)
    for i in range(n):
        t = i / n
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def flame(draw, cx, cy, s, cols):
    """A stylised flame: layered teardrops."""
    for k, col in enumerate(cols):
        sc = s * (1 - 0.22 * k)
        pts = []
        for a in range(0, 361, 12):
            r = sc * (1 + 0.35 * math.sin(math.radians(a * 2)))
            px = cx + r * math.sin(math.radians(a)) * 0.62
            py = cy + r * math.cos(math.radians(a)) * 0.9 - sc * 0.35
            pts.append((px, py))
        draw.polygon(pts, fill=col)


def smoke(draw, cx, cy, s, col):
    for dx, dy, r in [(-0.5, 0, 0.42), (0, -0.55, 0.55), (0.5, -1.0, 0.48),
                      (-0.1, -1.5, 0.5), (0.35, -1.9, 0.42)]:
        draw.ellipse([cx + dx * s - r * s, cy + dy * s - r * s,
                      cx + dx * s + r * s, cy + dy * s + r * s], fill=col)


def cloud(draw, x, y, s, col):
    for dx, dy, r in [(0, 0, 0.55), (0.55, 0.08, 0.45), (-0.55, 0.1, 0.42),
                      (0.2, -0.28, 0.4), (-0.25, -0.22, 0.36)]:
        draw.ellipse([x + dx * s - r * s, y + dy * s - r * s,
                      x + dx * s + r * s, y + dy * s + r * s], fill=col)


# ---------------------------------------------------------------- canvas
img = Image.new("RGB", (W, H), (247, 241, 227))
d = ImageDraw.Draw(img, "RGBA")

# paper: warm vertical gradient + faint fibre speckle
vgrad(d, (0, 0, W, H), (250, 244, 230), (238, 228, 205))
rnd = random.Random(27112026)
for _ in range(2600):
    x, y = rnd.randint(0, W - 1), rnd.randint(0, H - 1)
    a = rnd.randint(6, 26)
    d.point((x, y), fill=(120, 100, 60, a))

# ---------------------------------------------------------------- masthead
NAVY = (18, 35, 61)
GOLD = (201, 162, 39)
CREAM = (247, 241, 227)
d.rectangle([0, 0, W, 150], fill=NAVY)
d.rectangle([0, 150, W, 154], fill=GOLD)
d.rectangle([0, 146, W, 148], fill=(120, 90, 20))
for _ in range(90):
    x, y = rnd.randint(8, W - 8), rnd.randint(8, 142)
    d.ellipse([x, y, x + 2, y + 2], fill=(255, 255, 255, rnd.randint(18, 60)))
# small globe emblem, left
gx, gy, gr = 78, 75, 44
d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=(46, 111, 160))
d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], outline=GOLD, width=3)
for k in range(1, 4):
    d.arc([gx - gr, gy - gr + k * 14, gx + gr, gy + gr - k * 14],
          0, 360, fill=(180, 215, 235, 160), width=2)
d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], outline=(20, 60, 100), width=2)
d.polygon([(gx - 18, gy - 6), (gx - 2, gy - 22), (gx + 8, gy - 2),
           (gx + 20, gy - 12), (gx + 14, gy + 14), (gx - 6, gy + 20),
           (gx - 22, gy + 8)], fill=(96, 168, 92))
d.polygon([(gx + 24, gy + 18), (gx + 34, gy + 8), (gx + 36, gy + 22),
           (gx + 26, gy + 30)], fill=(96, 168, 92))

f_title = font(SERIF, 56)
f_date = font(SANSB, 30)
d.text((140, 26), "THE WORLD IN ONE DAY", font=f_title, fill=CREAM)
d.text((142, 96), "FRIDAY,  27  NOVEMBER  2026", font=f_date, fill=GOLD)
d.text((W - 252, 101), "ONE DAY  •  ONE WORLD", font=font(SANSB, 14),
       fill=(170, 190, 215))

# ---------------------------------------------------------------- ticker
d.rectangle([0, 154, W, 182], fill=(179, 38, 30))
d.text((18, 158), "TODAY  IN  BRIEF", font=font(SANSB, 19), fill=(255, 255, 255))
d.text((212, 160),
       "Kuwait drone kills 2 Italians  •  Trump to Putin: pull back  •  EU summit stalls",
       font=font(SANS, 16), fill=(255, 236, 220))

# ---------------------------------------------------------------- lead story
LX, LY, LW, LH = 16, 194, W - 32, 236
d.rounded_rectangle([LX + 4, LY + 5, LX + LW, LY + LH + 4], radius=10,
                    fill=(0, 0, 0, 60))
d.rounded_rectangle([LX, LY, LX + LW, LY + LH], radius=10, fill=(255, 253, 246),
                    outline=(200, 180, 140), width=2)
d.rectangle([LX, LY, LX + LW, LY + 34], fill=(18, 35, 61))
d.text((LX + 16, LY + 6), "LEAD STORY  —  GULF UNDER ATTACK", font=font(SANSB, 18),
       fill=GOLD)
d.text((LX + LW - 300, LY + 6), "KUWAIT  •  27 NOV", font=font(SANSB, 16),
       fill=(170, 190, 215))

# lead illustration: night sky, drone, radar dish, blast — left half
ix, iy, iw, ih = LX + 14, LY + 46, 330, 176
vgrad(d, (ix, iy, ix + iw, iy + ih), (24, 34, 58), (10, 18, 36))
d.rectangle([ix, iy, ix + iw, iy + ih], outline=(201, 162, 39), width=2)
for _ in range(46):
    sx, sy = rnd.randint(ix + 4, ix + iw - 4), rnd.randint(iy + 4, iy + ih - 60)
    d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255, rnd.randint(60, 170)))
# moon
d.ellipse([ix + 272, iy + 14, ix + 306, iy + 48], fill=(235, 228, 200))
d.ellipse([ix + 280, iy + 22, ix + 288, iy + 30], fill=(205, 198, 170))
# drone silhouette with red eye
dx, dy = ix + 120, iy + 52
d.polygon([(dx - 46, dy), (dx - 14, dy - 8), (dx + 14, dy - 8), (dx + 46, dy),
           (dx + 14, dy + 8), (dx - 14, dy + 8)], fill=(8, 10, 16))
d.ellipse([dx - 34, dy - 16, dx - 18, dy - 6], outline=(180, 190, 210), width=2)
d.ellipse([dx + 18, dy - 16, dx + 34, dy - 6], outline=(180, 190, 210), width=2)
d.ellipse([dx - 5, dy - 4, dx + 5, dy + 4], fill=(220, 40, 30))
# radar dish on a rooftop, lower left
d.rectangle([ix + 18, iy + ih - 34, ix + 210, iy + ih], fill=(16, 22, 34))
d.polygon([(ix + 30, iy + ih - 34), (ix + 66, iy + ih - 34),
           (ix + 60, iy + ih - 52), (ix + 36, iy + ih - 52)], fill=(30, 36, 48))
d.pieslice([ix + 22, iy + ih - 92, ix + 78, iy + ih - 36], 200, 340,
           fill=(90, 110, 140))
d.arc([ix + 22, iy + ih - 92, ix + 78, iy + ih - 36], 200, 340,
      fill=(201, 162, 39), width=3)
d.line([ix + 50, iy + ih - 52, ix + 50, iy + ih - 34], fill=(201, 162, 39),
       width=3)
# blast + smoke on the right
flame(d, ix + 258, iy + ih - 30, 26, [(255, 120, 20), (255, 180, 40),
                                      (255, 230, 120)])
smoke(d, ix + 258, iy + 78, 13, (70, 70, 78, 210))
smoke(d, ix + 300, iy + 96, 10, (70, 70, 78, 170))
# dotted flight path
for t in range(0, 11):
    px = ix + 40 + t * 18
    py = iy + 40 + int(18 * math.sin(t * 0.7))
    d.ellipse([px, py, px + 4, py + 4], fill=(255, 200, 90))

# lead text, right half
tx = LX + 372
f_lead = font(SERIF, 40)
for i, line in enumerate(["DRONE ATTACK ON", "KUWAIT KILLS TWO"]):
    d.text((tx, LY + 48 + i * 46), line, font=f_lead, fill=(18, 35, 61))
d.rectangle([tx, LY + 146, tx + 120, LY + 150], fill=(179, 38, 30))
deck = ("Two Italian technicians dead at an air-defence site; Kuwait and "
        "Italy blame Iranian drones. Tehran denies it. A Kuwaiti and a "
        "Pakistani were also hurt.")
f_deck = font(SANS, 20)
y = LY + 160
for line in wrap(deck, f_deck, LW - 372 - 24, d):
    d.text((tx, y), line, font=f_deck, fill=(40, 40, 40))
    y += 26

# ---------------------------------------------------------------- story grid
stories = [
    ("UKRAINE", "TRUMP TO PUTIN: PULL BACK",
     "Trump asks Putin to end aggression in Europe; Zelenskiy warns of a new mass strike.",
     "ukraine", (20, 70, 140)),
    ("BRUSSELS, EU", "SUMMIT ENDS IN DEADLOCK",
     "Leaders leave early with no deal; the \u20ac45bn Ukraine loan is pushed to December.",
     "brussels", (30, 50, 96)),
    ("DR CONGO", "EBOLA PASSES 12,000 CASES",
     "12,021 cases, 5,904 dead \u2014 the second-biggest outbreak on record; aid blocked by fighting.",
     "congo", (120, 40, 30)),
    ("UNITED STATES", "STORMS BLACK OUT 800,000",
     "Thanksgiving storms cut power on the East Coast and delay thousands of flights.",
     "storms", (30, 60, 90)),
    ("UNITED KINGDOM", "UK CALLS UP 100,000 VETERANS",
     "Reservists told to refresh their details and join exercises as readiness drive widens.",
     "uk", (90, 30, 60)),
    ("AFRICA", "HIV SHOT REACHES AFRICA",
     "A twice-yearly prevention jab, nearly 100% effective, starts reaching clinics.",
     "hiv", (24, 90, 60)),
]
GX, GY = 16, 442
CW, CH, GAP = 318, 196, 9
f_kick = font(SANSB, 14)
f_head = font(SANSB, 20)
f_body = font(SANS, 15)


def draw_scene(kind, x, y, w, h):
    """Small drawn scene for a story panel."""
    if kind == "ukraine":
        vgrad(d, (x, y, x + w, y + h), (70, 110, 170), (20, 50, 100))
        # blue-yellow sky bands
        d.rectangle([x, y + h - 30, x + w, y + h], fill=(255, 210, 60))
        d.rectangle([x, y + h - 30, x + w, y + h - 24], fill=(30, 90, 170))
        for bx, bh, bw in [(0, 40, 46), (52, 54, 40), (98, 44, 52),
                           (156, 60, 44), (206, 42, 46), (258, 52, 60)]:
            d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h - 30],
                        fill=(26, 34, 52))
            for wy in range(y + h - bh + 8, y + h - 36, 14):
                d.rectangle([x + bx + 8, wy, x + bx + 16, wy + 7],
                            fill=(255, 210, 110, 220))
        # missile streak
        d.line([x + 40, y + 16, x + 150, y + 44], fill=(255, 240, 180), width=4)
        d.ellipse([x + 146, y + 40, x + 158, y + 52], fill=(255, 240, 180))
        d.line([x + 180, y + 8, x + 260, y + 30], fill=(255, 200, 120), width=3)
    elif kind == "brussels":
        vgrad(d, (x, y, x + w, y + h), (32, 56, 96), (16, 30, 60))
        # EU circle of stars
        cx, cy = x + w // 2, y + h // 2 + 2
        for k in range(12):
            ang = math.radians(k * 30 - 90)
            sx, sy = cx + int(58 * math.cos(ang)), cy + int(26 * math.sin(ang))
            d.polygon([(sx, sy - 7), (sx + 2, sy - 2), (sx + 7, sy - 1),
                       (sx + 3, sy + 3), (sx + 4, sy + 8), (sx, sy + 5),
                       (sx - 4, sy + 8), (sx - 3, sy + 3), (sx - 7, sy - 1),
                       (sx - 2, sy - 2)], fill=(255, 215, 0))
        # table + flags of member states
        d.rectangle([x + 40, y + h - 26, x + w - 40, y + h - 14],
                    fill=(120, 90, 50))
        for i, col in enumerate([(0, 60, 140), (200, 40, 40), (20, 100, 60),
                                 (220, 180, 40), (140, 40, 120)]):
            fx = x + 70 + i * 36
            d.line([fx, y + h - 26, fx, y + h - 52], fill=(220, 220, 220),
                   width=2)
            d.rectangle([fx, y + h - 52, fx + 24, y + h - 40], fill=col)
    elif kind == "congo":
        vgrad(d, (x, y, x + w, y + h), (150, 110, 70), (90, 60, 40))
        # clinic tent + red cross
        d.polygon([(x + 30, y + h - 10), (x + 130, y + 18), (x + 230, y + h - 10)],
                  fill=(245, 240, 225))
        d.polygon([(x + 30, y + h - 10), (x + 130, y + 18), (x + 230, y + h - 10)],
                  outline=(180, 150, 100), width=2)
        d.rectangle([x + 118, y + 22, x + 142, y + 46], fill=(200, 40, 40))
        d.rectangle([x + 126, y + 14, x + 134, y + 54], fill=(200, 40, 40))
        d.rectangle([x + 118, y + 30, x + 142, y + 38], fill=(200, 40, 40))
        # small figures queueing
        for i, fx in enumerate([250, 272, 294]):
            d.ellipse([fx, y + h - 34, fx + 10, y + h - 24], fill=(40, 32, 28))
            d.rectangle([fx + 1, y + h - 24, fx + 9, y + h - 8],
                        fill=(60 + i * 30, 70, 110))
        d.rectangle([x, y + h - 8, x + w, y + h], fill=(70, 50, 32))
    elif kind == "storms":
        vgrad(d, (x, y, x + w, y + h), (70, 90, 120), (36, 50, 76))
        cloud(d, x + 62, y + 12, 24, (52, 62, 82))
        cloud(d, x + 250, y + 10, 26, (44, 54, 74))
        cloud(d, x + 160, y + 26, 20, (60, 70, 92))
        for rx in range(x + 10, x + w, 16):
            d.line([rx, y + 44, rx - 5, y + 66], fill=(160, 180, 210), width=2)
        # lightning bolt
        d.polygon([(x + 150, y + 30), (x + 128, y + 58), (x + 142, y + 58),
                   (x + 124, y + 74), (x + 158, y + 46), (x + 144, y + 46),
                   (x + 162, y + 30)], fill=(255, 225, 80))
        # dark houses, one window lit
        for bx, bw in [(20, 60), (100, 70), (200, 60), (272, 46)]:
            d.rectangle([x + bx, y + h - 34, x + bx + bw, y + h],
                        fill=(24, 28, 40))
        d.rectangle([x + 118, y + h - 26, x + 126, y + h - 16],
                    fill=(255, 210, 110))
    elif kind == "uk":
        vgrad(d, (x, y, x + w, y + h), (120, 50, 60), (60, 28, 40))
        # Union Jack panel
        d.rectangle([x + 14, y + 6, x + 110, y + 44], fill=(30, 50, 110))
        d.rectangle([x + 14, y + 6, x + 110, y + 44], outline=(255, 255, 255),
                    width=2)
        d.line([x + 14, y + 6, x + 110, y + 44], fill=(255, 255, 255), width=4)
        d.line([x + 110, y + 6, x + 14, y + 44], fill=(255, 255, 255), width=4)
        d.line([x + 62, y + 6, x + 62, y + 44], fill=(200, 40, 40), width=8)
        d.line([x + 14, y + 25, x + 110, y + 25], fill=(200, 40, 40), width=8)
        # row of helmets
        for i in range(5):
            hx = x + 150 + i * 34
            d.pieslice([hx, y + 16, hx + 28, y + 42], 180, 360,
                       fill=(70, 90, 70))
            d.rectangle([hx - 2, y + 40, hx + 30, y + 44], fill=(50, 70, 50))
        d.rectangle([x + 14, y + 52, x + w - 14, y + 64], fill=(245, 240, 225))
        d.text((x + 20, y + 53), "100,000  CALLED UP", font=font(SANSB, 11),
               fill=(18, 35, 61))
    elif kind == "hiv":
        vgrad(d, (x, y, x + w, y + h), (70, 140, 110), (30, 80, 66))
        # shield
        cx, cy = x + 80, y + 32
        d.polygon([(cx - 40, cy - 22), (cx + 40, cy - 22), (cx + 40, cy + 6),
                   (cx, cy + 32), (cx - 40, cy + 6)], fill=(240, 248, 240))
        d.polygon([(cx - 40, cy - 22), (cx + 40, cy - 22), (cx + 40, cy + 6),
                   (cx, cy + 32), (cx - 40, cy + 6)], outline=(201, 162, 39),
                  width=3)
        d.line([cx - 20, cy - 2, cx - 5, cy + 12], fill=(40, 140, 70), width=6)
        d.line([cx - 5, cy + 12, cx + 24, cy - 16], fill=(40, 140, 70), width=6)
        # syringe + vial
        d.rectangle([x + 180, y + 14, x + 196, y + 46], fill=(220, 230, 240))
        d.rectangle([x + 180, y + 14, x + 196, y + 22], fill=(90, 160, 220))
        d.line([x + 188, y + 46, x + 188, y + 54], fill=(220, 230, 240), width=3)
        d.rectangle([x + 238, y + 26, x + 268, y + 56], fill=(240, 240, 235))
        d.rectangle([x + 238, y + 26, x + 268, y + 34], fill=(201, 162, 39))
        d.rectangle([x + 244, y + 40, x + 262, y + 50], fill=(90, 160, 220))
        # calendar ticks: twice a year
        d.text((x + 176, y + 52), "2× A YEAR", font=font(SANSB, 12),
               fill=(255, 255, 255))


for idx, (kick, head, body, kind, accent) in enumerate(stories):
    col, row = idx % 3, idx // 3
    px = GX + col * (CW + GAP)
    py = GY + row * (CH + GAP)
    d.rounded_rectangle([px + 3, py + 4, px + CW, py + CH + 3], radius=8,
                        fill=(0, 0, 0, 55))
    d.rounded_rectangle([px, py, px + CW, py + CH], radius=8,
                        fill=(255, 253, 246), outline=(200, 180, 140), width=2)
    draw_scene(kind, px + 2, py + 2, CW - 4, 66)
    d.rectangle([px + 2, py + 68, px + CW - 2, py + 70], fill=accent)
    d.text((px + 12, py + 76), kick, font=f_kick, fill=accent)
    y = py + 96
    for line in wrap(head, f_head, CW - 24, d):
        d.text((px + 12, y), line, font=f_head, fill=(18, 35, 61))
        y += 24
    for line in wrap(body, f_body, CW - 24, d):
        d.text((px + 12, y), line, font=f_body, fill=(52, 52, 52))
        y += 19

# ---------------------------------------------------------------- also today
AX, AY = 16, 858
d.rectangle([AX, AY, W - 16, AY + 30], fill=(18, 35, 61))
d.text((AX + 14, AY + 5), "ALSO TODAY", font=font(SANSB, 18), fill=GOLD)
d.text((AX + 170, AY + 7), "—  the rest of the world's day  —",
       font=font(SANS, 15), fill=(170, 190, 215))
also = [
    ("ECB", "De Cos picked as next president."),
    ("SAUDI ARABIA", "Jazan refinery strike kills 1."),
    ("TRADE", "US partners reject the tariff case."),
    ("NORTH KOREA", "Kim: nuclear arms irreversible."),
    ("CAIRO", "Driver held over tanker fire that killed 31."),
    ("INDONESIA", "Search on for trapped miners after flood."),
]
f_ahead = font(SANSB, 15)
f_abody = font(SANS, 14)
for i, (h, b) in enumerate(also):
    col, row = i % 3, i // 3
    ax = AX + col * (CW + GAP)
    ay = AY + 38 + row * 44
    d.rounded_rectangle([ax, ay, ax + CW, ay + 40], radius=6,
                        fill=(255, 253, 246), outline=(200, 180, 140), width=1)
    d.rectangle([ax, ay, ax + 5, ay + 40], fill=GOLD)
    d.text((ax + 12, ay + 4), h + " — ", font=f_ahead, fill=(179, 38, 30))
    tw = d.textlength(h + " — ", font=f_ahead)
    lines = wrap(b, f_abody, CW - 24 - tw, d)
    d.text((ax + 12 + tw, ay + 5), lines[0] if lines else "", font=f_abody,
           fill=(40, 40, 40))
    if len(lines) > 1:
        d.text((ax + 12, ay + 22), lines[1], font=f_abody, fill=(40, 40, 40))

# ---------------------------------------------------------------- footer
FY = 974
d.rectangle([16, FY - 2, W - 16, FY], fill=(201, 162, 39))
d.text((16, FY + 6),
       "Also: Hamas weighs its response to Israeli strikes  •  Spain votes Sunday  •  Trump: Putin welcome at the G20",
       font=font(SANS, 13), fill=(80, 70, 55))
d.text((16, FY + 24), "Sources: Reuters, CNN, WSJ, AP — every story happened or was first reported on 27 November 2026.",
       font=font(SANS, 12), fill=(110, 100, 85))

# outer double border
d.rectangle([4, 4, W - 5, H - 5], outline=(18, 35, 61), width=3)
d.rectangle([10, 10, W - 11, H - 11], outline=(201, 162, 39), width=1)

# grain: white speckles only where the noise is above its mean, so the
# picture stays vivid and the file gains rich, non-flat texture
noise = Image.effect_noise((W, H), 14).convert("L")
img = Image.composite(Image.new("RGB", (W, H), (255, 255, 255)),
                      img, noise.point(lambda v: max(0, int((v - 128) * 0.12))))
img.save(OUT, "PNG", optimize=True)
print("saved", OUT)
