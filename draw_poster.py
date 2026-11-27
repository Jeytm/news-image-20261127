#!/usr/bin/env python3
"""Friday, 27 November 2026 — "The World in One Day" poster.

A one-day world-news front page, painted entirely with Pillow shapes
(no photographs, no downloaded art). Every story on the page happened,
or was first reported, on 27 November 2026, and each one was checked
against at least two news sources (Reuters, CNN, WSJ, AP, 10 Things).

The lead: an Iranian drone attack on Kuwait kills two Italian
technicians. Around it: Trump telling Putin to pull back, the EU
summit stalling, Ebola passing 12,000 cases in Congo, Thanksgiving
storms blacking out 800,000 Americans, Britain calling up 100,000
veterans, and an HIV prevention jab reaching Africa.

Run: python3 draw_poster.py  ->  writes entry.png (1024x1024).
"""
import math
import random

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
OUTFILE = "entry.png"

INK = (18, 35, 61)          # deep navy
GILT = (201, 162, 39)       # gold rule
PAPER = (250, 244, 230)     # warm paper
CARD = (255, 253, 246)      # card face
BLOOD = (179, 38, 30)       # alert red
BODY = (52, 52, 52)

SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def load(path, size):
    return ImageFont.truetype(path, size)


def split_lines(text, fnt, width, pen):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if pen.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


class Poster:
    """Owns the canvas and the small drawing vocabulary."""

    def __init__(self, seed=27112026):
        self.img = Image.new("RGB", (PAGE, PAGE), PAPER)
        self.pen = ImageDraw.Draw(self.img, "RGBA")
        self.rng = random.Random(seed)
        self._paper_wash()

    def _paper_wash(self):
        p = self.pen
        top, bottom = (250, 244, 230), (236, 226, 203)
        for row in range(PAGE):
            t = row / PAGE
            col = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
            p.line([(0, row), (PAGE, row)], fill=col)
        for _ in range(2400):
            x, y = self.rng.randint(0, PAGE - 1), self.rng.randint(0, PAGE - 1)
            p.point((x, y), fill=(120, 100, 60, self.rng.randint(6, 24)))

    def shade(self, box, hi, lo):
        """Vertical gradient inside box (x0, y0, x1, y1)."""
        x0, y0, x1, y1 = box
        span = max(1, y1 - y0)
        for i in range(span):
            t = i / span
            col = tuple(int(hi[k] + (lo[k] - hi[k]) * t) for k in range(3))
            self.pen.line([(x0, y0 + i), (x1, y0 + i)], fill=col)

    def burst(self, cx, cy, s, layers):
        """Stylised flame: stacked wobbly teardrops, hot core last."""
        for k, col in enumerate(layers):
            sc = s * (1 - 0.22 * k)
            pts = []
            for deg in range(0, 361, 12):
                r = sc * (1 + 0.35 * math.sin(math.radians(deg * 2)))
                pts.append((cx + r * math.sin(math.radians(deg)) * 0.62,
                            cy + r * math.cos(math.radians(deg)) * 0.9 - sc * 0.35))
            self.pen.polygon(pts, fill=col)

    def puff(self, cx, cy, s, col):
        for dx, dy, r in [(-0.5, 0, 0.42), (0, -0.55, 0.55), (0.5, -1.0, 0.48),
                          (-0.1, -1.5, 0.5), (0.35, -1.9, 0.42)]:
            self.pen.ellipse([cx + dx * s - r * s, cy + dy * s - r * s,
                              cx + dx * s + r * s, cy + dy * s + r * s],
                             fill=col)

    def blob(self, x, y, s, col):
        for dx, dy, r in [(0, 0, 0.55), (0.55, 0.08, 0.45), (-0.55, 0.1, 0.42),
                          (0.2, -0.28, 0.4), (-0.25, -0.22, 0.36)]:
            self.pen.ellipse([x + dx * s - r * s, y + dy * s - r * s,
                              x + dx * s + r * s, y + dy * s + r * s],
                             fill=col)

    def para(self, text, fnt, x, y, width, fill, leading):
        """Draw wrapped text; return the y just below the last line."""
        for line in split_lines(text, fnt, width, self.pen):
            self.pen.text((x, y), line, font=fnt, fill=fill)
            y += leading
        return y

    def masthead(self):
        p = self.pen
        p.rectangle([0, 0, PAGE, 150], fill=INK)
        p.rectangle([0, 150, PAGE, 154], fill=GILT)
        p.rectangle([0, 146, PAGE, 148], fill=(120, 90, 20))
        for _ in range(90):
            x, y = self.rng.randint(8, PAGE - 8), self.rng.randint(8, 142)
            p.ellipse([x, y, x + 2, y + 2],
                      fill=(255, 255, 255, self.rng.randint(18, 60)))
        gx, gy, gr = 78, 75, 44
        p.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=(46, 111, 160))
        p.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], outline=GILT, width=3)
        for k in range(1, 4):
            p.arc([gx - gr, gy - gr + k * 14, gx + gr, gy + gr - k * 14],
                  0, 360, fill=(180, 215, 235, 160), width=2)
        p.polygon([(gx - 18, gy - 6), (gx - 2, gy - 22), (gx + 8, gy - 2),
                   (gx + 20, gy - 12), (gx + 14, gy + 14), (gx - 6, gy + 20),
                   (gx - 22, gy + 8)], fill=(96, 168, 92))
        p.polygon([(gx + 24, gy + 18), (gx + 34, gy + 8), (gx + 36, gy + 22),
                   (gx + 26, gy + 30)], fill=(96, 168, 92))
        p.text((140, 26), "THE WORLD IN ONE DAY", font=load(SERIFB, 56),
               fill=(247, 241, 227))
        p.text((142, 96), "FRIDAY,  27  NOVEMBER  2026", font=load(SANSB, 30),
               fill=GILT)
        p.text((PAGE - 252, 101), "ONE DAY  •  ONE WORLD",
               font=load(SANSB, 14), fill=(170, 190, 215))

    def ticker(self, text):
        p = self.pen
        p.rectangle([0, 154, PAGE, 182], fill=BLOOD)
        p.text((18, 158), "TODAY  IN  BRIEF", font=load(SANSB, 19),
               fill=(255, 255, 255))
        p.text((212, 160), text, font=load(SANS, 16), fill=(255, 236, 220))

    def lead(self):
        """The big Kuwait story: art on the left, headline on the right."""
        p = self.pen
        x0, y0, w, h = 16, 194, PAGE - 32, 236
        p.rounded_rectangle([x0 + 4, y0 + 5, x0 + w, y0 + h + 4], radius=10,
                            fill=(0, 0, 0, 60))
        p.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=10, fill=CARD,
                            outline=(200, 180, 140), width=2)
        p.rectangle([x0, y0, x0 + w, y0 + 34], fill=INK)
        p.text((x0 + 16, y0 + 6), "LEAD STORY  —  GULF UNDER ATTACK",
               font=load(SANSB, 18), fill=GILT)
        p.text((x0 + w - 300, y0 + 6), "KUWAIT  •  27 NOV",
               font=load(SANSB, 16), fill=(170, 190, 215))
        # --- night-desert panel
        ix, iy, iw, ih = x0 + 14, y0 + 46, 330, 176
        self.shade((ix, iy, ix + iw, iy + ih), (26, 34, 60), (10, 18, 36))
        p.rectangle([ix, iy, ix + iw, iy + ih], outline=GILT, width=2)
        for _ in range(46):
            sx = self.rng.randint(ix + 4, ix + iw - 4)
            sy = self.rng.randint(iy + 4, iy + ih - 60)
            p.ellipse([sx, sy, sx + 2, sy + 2],
                      fill=(255, 255, 255, self.rng.randint(60, 170)))
        p.ellipse([ix + 272, iy + 14, ix + 306, iy + 48],
                  fill=(235, 228, 200))
        p.ellipse([ix + 280, iy + 22, ix + 288, iy + 30],
                  fill=(205, 198, 170))
        # drone with a searchlight beam sweeping down
        dx, dy = ix + 120, iy + 52
        p.polygon([(dx - 46, dy), (dx - 14, dy - 8), (dx + 14, dy - 8),
                   (dx + 46, dy), (dx + 14, dy + 8), (dx - 14, dy + 8)],
                  fill=(8, 10, 16))
        p.ellipse([dx - 34, dy - 16, dx - 18, dy - 6],
                  outline=(180, 190, 210), width=2)
        p.ellipse([dx + 18, dy - 16, dx + 34, dy - 6],
                  outline=(180, 190, 210), width=2)
        p.ellipse([dx - 5, dy - 4, dx + 5, dy + 4], fill=(220, 40, 30))
        p.polygon([(dx - 10, dy + 8), (dx + 10, dy + 8),
                   (dx + 52, iy + ih - 30), (dx - 52, iy + ih - 30)],
                  fill=(255, 230, 150, 46))
        # dunes + radar + blast
        p.polygon([(ix, iy + ih), (ix + 130, iy + ih - 42),
                   (ix + 240, iy + ih), (ix + iw, iy + ih - 26),
                   (ix + iw, iy + ih)], fill=(16, 22, 34))
        p.pieslice([ix + 22, iy + ih - 92, ix + 78, iy + ih - 36], 200, 340,
                   fill=(90, 110, 140))
        p.arc([ix + 22, iy + ih - 92, ix + 78, iy + ih - 36], 200, 340,
              fill=GILT, width=3)
        self.burst(ix + 258, iy + ih - 30, 26,
                   [(255, 120, 20), (255, 180, 40), (255, 230, 120)])
        self.puff(ix + 258, iy + 78, 13, (70, 70, 78, 210))
        self.puff(ix + 300, iy + 96, 10, (70, 70, 78, 170))
        # --- headline + deck
        tx = x0 + 372
        for i, line in enumerate(["DRONE ATTACK ON", "KUWAIT KILLS TWO"]):
            p.text((tx, y0 + 48 + i * 46), line, font=load(SERIFB, 40),
                   fill=INK)
        p.rectangle([tx, y0 + 146, tx + 120, y0 + 150], fill=BLOOD)
        deck = ("Two Italian technicians dead at an air-defence site; Kuwait "
                "and Italy blame Iranian drones. Tehran denies it. A Kuwaiti "
                "and a Pakistani were also hurt.")
        self.para(deck, load(SANS, 20), tx, y0 + 160, w - 372 - 24,
                  (40, 40, 40), 26)

    def card(self, px, py, cw, ch, kick, head, body, kind, accent):
        """One grid story: a drawn scene strip, then kicker/head/body."""
        p = self.pen
        p.rounded_rectangle([px + 3, py + 4, px + cw, py + ch + 3], radius=8,
                            fill=(0, 0, 0, 55))
        p.rounded_rectangle([px, py, px + cw, py + ch], radius=8, fill=CARD,
                            outline=(200, 180, 140), width=2)
        self.scene(kind, px + 2, py + 2, cw - 4, 66)
        p.rectangle([px + 2, py + 68, px + cw - 2, py + 70], fill=accent)
        p.text((px + 12, py + 76), kick, font=load(SANSB, 14), fill=accent)
        y = self.para(head, load(SANSB, 20), px + 12, py + 96, cw - 24, INK, 24)
        self.para(body, load(SANS, 15), px + 12, y, cw - 24, BODY, 19)

    def scene(self, kind, x, y, w, h):
        """Small drawn scene for a story card."""
        p = self.pen
        if kind == "ukraine":
            # blue sky over a gold wheat field, missile trail overhead
            self.shade((x, y, x + w, y + h), (70, 110, 170), (30, 70, 130))
            p.rectangle([x, y + h - 26, x + w, y + h], fill=(232, 190, 60))
            for wx in range(x + 8, x + w - 8, 14):
                p.line([wx, y + h - 26, wx + 4, y + h - 12],
                       fill=(180, 140, 40), width=2)
            for bx, bh, bw in [(0, 40, 46), (52, 54, 40), (98, 44, 52),
                               (156, 60, 44), (206, 42, 46), (258, 52, 60)]:
                p.rectangle([x + bx, y + h - bh, x + bx + bw, y + h - 26],
                            fill=(26, 34, 52))
                for wy in range(y + h - bh + 8, y + h - 32, 14):
                    p.rectangle([x + bx + 8, wy, x + bx + 16, wy + 7],
                                fill=(255, 210, 110, 220))
            p.line([x + 40, y + 16, x + 150, y + 44],
                   fill=(255, 240, 180), width=4)
            p.ellipse([x + 146, y + 40, x + 158, y + 52],
                      fill=(255, 240, 180))
            p.line([x + 180, y + 8, x + 260, y + 30],
                   fill=(255, 200, 120), width=3)
        elif kind == "brussels":
            # hemicycle: arc of seats under a ring of stars
            self.shade((x, y, x + w, y + h), (32, 56, 96), (16, 30, 60))
            cx, cy = x + w // 2, y + 34
            for k in range(12):
                ang = math.radians(k * 30 - 90)
                sx = cx + int(58 * math.cos(ang))
                sy = cy + int(26 * math.sin(ang))
                p.polygon([(sx, sy - 7), (sx + 2, sy - 2), (sx + 7, sy - 1),
                           (sx + 3, sy + 3), (sx + 4, sy + 8), (sx, sy + 5),
                           (sx - 4, sy + 8), (sx - 3, sy + 3), (sx - 7, sy - 1),
                           (sx - 2, sy - 2)], fill=(255, 215, 0))
            for row, (ry, n, sc) in enumerate([(y + 46, 7, 1.0), (y + 56, 9, 0.85)]):
                for i in range(n):
                    sx = x + 40 + i * ((w - 80) // max(1, n - 1))
                    p.ellipse([sx - 7 * sc, ry - 5, sx + 7 * sc, ry + 5],
                              fill=(150, 130, 90) if row == 0 else (110, 95, 70))
            p.rectangle([x + 40, y + h - 10, x + w - 40, y + h - 4],
                        fill=(120, 90, 50))
        elif kind == "congo":
            # clinic tent with a red cross, queue of figures
            self.shade((x, y, x + w, y + h), (150, 110, 70), (90, 60, 40))
            p.polygon([(x + 30, y + h - 10), (x + 130, y + 18),
                       (x + 230, y + h - 10)], fill=(245, 240, 225))
            p.polygon([(x + 30, y + h - 10), (x + 130, y + 18),
                       (x + 230, y + h - 10)], outline=(180, 150, 100), width=2)
            p.rectangle([x + 118, y + 22, x + 142, y + 46], fill=(200, 40, 40))
            p.rectangle([x + 126, y + 14, x + 134, y + 54], fill=(200, 40, 40))
            for i, fx in enumerate([250, 272, 294]):
                p.ellipse([fx, y + h - 34, fx + 10, y + h - 24],
                          fill=(40, 32, 28))
                p.rectangle([fx + 1, y + h - 24, fx + 9, y + h - 8],
                            fill=(60 + i * 30, 70, 110))
            p.rectangle([x, y + h - 8, x + w, y + h], fill=(70, 50, 32))
        elif kind == "storms":
            # black clouds, rain, lightning, dark houses
            self.shade((x, y, x + w, y + h), (70, 90, 120), (36, 50, 76))
            self.blob(x + 62, y + 12, 24, (52, 62, 82))
            self.blob(x + 250, y + 10, 26, (44, 54, 74))
            self.blob(x + 160, y + 26, 20, (60, 70, 92))
            for rx in range(x + 10, x + w, 16):
                p.line([rx, y + 44, rx - 5, y + 64],
                       fill=(160, 180, 210), width=2)
            p.polygon([(x + 150, y + 30), (x + 128, y + 56), (x + 142, y + 56),
                       (x + 124, y + 74), (x + 158, y + 46), (x + 144, y + 46),
                       (x + 162, y + 30)], fill=(255, 225, 80))
            for bx, bw in [(20, 60), (100, 70), (200, 60), (272, 46)]:
                p.rectangle([x + bx, y + h - 34, x + bx + bw, y + h],
                            fill=(24, 28, 40))
            p.rectangle([x + 118, y + h - 26, x + 126, y + h - 16],
                        fill=(255, 210, 110))
        elif kind == "uk":
            # Union Jack + row of helmets + call-up slip
            self.shade((x, y, x + w, y + h), (120, 50, 60), (60, 28, 40))
            p.rectangle([x + 14, y + 6, x + 110, y + 44], fill=(30, 50, 110))
            p.rectangle([x + 14, y + 6, x + 110, y + 44],
                        outline=(255, 255, 255), width=2)
            p.line([x + 14, y + 6, x + 110, y + 44], fill=(255, 255, 255),
                   width=4)
            p.line([x + 110, y + 6, x + 14, y + 44], fill=(255, 255, 255),
                   width=4)
            p.line([x + 62, y + 6, x + 62, y + 44], fill=(200, 40, 40), width=8)
            p.line([x + 14, y + 25, x + 110, y + 25], fill=(200, 40, 40),
                   width=8)
            for i in range(5):
                hx = x + 150 + i * 34
                p.pieslice([hx, y + 16, hx + 28, y + 42], 180, 360,
                           fill=(70, 90, 70))
                p.rectangle([hx - 2, y + 40, hx + 30, y + 44],
                            fill=(50, 70, 50))
            p.rectangle([x + 14, y + 52, x + w - 14, y + 64],
                        fill=(245, 240, 225))
            p.text((x + 20, y + 53), "100,000  CALLED UP",
                   font=load(SANSB, 11), fill=INK)
        elif kind == "hiv":
            # shield with a tick, syringe and vial, "2x a year"
            self.shade((x, y, x + w, y + h), (70, 140, 110), (30, 80, 66))
            cx, cy = x + 80, y + 32
            p.polygon([(cx - 40, cy - 22), (cx + 40, cy - 22),
                       (cx + 40, cy + 6), (cx, cy + 32), (cx - 40, cy + 6)],
                      fill=(240, 248, 240))
            p.polygon([(cx - 40, cy - 22), (cx + 40, cy - 22),
                       (cx + 40, cy + 6), (cx, cy + 32), (cx - 40, cy + 6)],
                      outline=GILT, width=3)
            p.line([cx - 20, cy - 2, cx - 5, cy + 12], fill=(40, 140, 70),
                   width=6)
            p.line([cx - 5, cy + 12, cx + 24, cy - 16], fill=(40, 140, 70),
                   width=6)
            p.rectangle([x + 180, y + 14, x + 196, y + 46],
                        fill=(220, 230, 240))
            p.rectangle([x + 180, y + 14, x + 196, y + 22],
                        fill=(90, 160, 220))
            p.line([x + 188, y + 46, x + 188, y + 54], fill=(220, 230, 240),
                   width=3)
            p.rectangle([x + 238, y + 26, x + 268, y + 56],
                        fill=(240, 240, 235))
            p.rectangle([x + 238, y + 26, x + 268, y + 34], fill=GILT)
            p.rectangle([x + 244, y + 40, x + 262, y + 50],
                        fill=(90, 160, 220))
            p.text((x + 176, y + 52), "2× A YEAR", font=load(SANSB, 12),
                   fill=(255, 255, 255))

    def also_today(self, items):
        p = self.pen
        x0, y0 = 16, 858
        p.rectangle([x0, y0, PAGE - 16, y0 + 30], fill=INK)
        p.text((x0 + 14, y0 + 5), "ALSO TODAY", font=load(SANSB, 18), fill=GILT)
        p.text((x0 + 170, y0 + 7), "—  the rest of the world's day  —",
               font=load(SANS, 15), fill=(170, 190, 215))
        cw, gap = 318, 9
        for i, (head, body) in enumerate(items):
            col, row = i % 3, i // 3
            ax = x0 + col * (cw + gap)
            ay = y0 + 36 + row * 40
            p.rounded_rectangle([ax, ay, ax + cw, ay + 38], radius=6,
                                fill=CARD, outline=(200, 180, 140), width=1)
            p.rectangle([ax, ay, ax + 5, ay + 38], fill=GILT)
            label = head + " — "
            p.text((ax + 12, ay + 4), label, font=load(SANSB, 15), fill=BLOOD)
            tw = p.textlength(label, font=load(SANSB, 15))
            lines = split_lines(body, load(SANS, 14), cw - 24 - tw, p)
            p.text((ax + 12 + tw, ay + 5), lines[0] if lines else "",
                   font=load(SANS, 14), fill=(40, 40, 40))
            if len(lines) > 1:
                p.text((ax + 12, ay + 20), lines[1], font=load(SANS, 14),
                       fill=(40, 40, 40))

    def footer(self):
        p = self.pen
        fy = 976
        p.rectangle([16, fy - 2, PAGE - 16, fy], fill=GILT)
        p.text((16, fy + 6),
               "Also: Hamas weighs its response to Israeli strikes  •  Spain votes Sunday  •  Trump: Putin welcome at the G20",
               font=load(SANS, 13), fill=(80, 70, 55))
        p.text((16, fy + 24),
               "Sources: Reuters, CNN, WSJ, AP — every story happened or was first reported on 27 November 2026.",
               font=load(SANS, 12), fill=(110, 100, 85))
        p.rectangle([4, 4, PAGE - 5, PAGE - 5], outline=INK, width=3)
        p.rectangle([10, 10, PAGE - 11, PAGE - 11], outline=GILT, width=1)

    def finish(self):
        """Grain the paper so the flat areas gain texture, then save."""
        noise = Image.effect_noise((PAGE, PAGE), 14).convert("L")
        self.img = Image.composite(
            Image.new("RGB", (PAGE, PAGE), (255, 255, 255)), self.img,
            noise.point(lambda v: max(0, int((v - 128) * 0.12))))
        self.img.save(OUTFILE, "PNG", optimize=True)
        print("saved", OUTFILE)


GRID = [
    ("UKRAINE", "TRUMP TO PUTIN: PULL BACK",
     "Trump asks Putin to end aggression in Europe; Zelenskiy warns of a new mass strike.",
     "ukraine", (20, 70, 140)),
    ("BRUSSELS, EU", "SUMMIT ENDS IN DEADLOCK",
     "Leaders leave early with no deal; the €45bn Ukraine loan is pushed to December.",
     "brussels", (30, 50, 96)),
    ("DR CONGO", "EBOLA PASSES 12,000 CASES",
     "12,021 cases, 5,904 dead — the second-biggest outbreak on record; aid blocked by fighting.",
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

ALSO = [
    ("ECB", "De Cos picked as next president."),
    ("SAUDI ARABIA", "Jazan refinery strike kills 1."),
    ("TRADE", "US partners reject the tariff case."),
    ("NORTH KOREA", "Kim: nuclear arms irreversible."),
    ("CAIRO", "Driver held over tanker fire that killed 31."),
    ("INDONESIA", "Search on for trapped miners after flood."),
]


def main():
    poster = Poster()
    poster.masthead()
    poster.ticker("Kuwait drone kills 2 Italians  •  Trump to Putin: pull back  •  EU summit stalls")
    poster.lead()
    cw, ch, gap = 318, 196, 9
    for idx, (kick, head, body, kind, accent) in enumerate(GRID):
        col, row = idx % 3, idx // 3
        poster.card(16 + col * (cw + gap), 442 + row * (ch + gap),
                    cw, ch, kick, head, body, kind, accent)
    poster.also_today(ALSO)
    poster.footer()
    poster.finish()


if __name__ == "__main__":
    main()
