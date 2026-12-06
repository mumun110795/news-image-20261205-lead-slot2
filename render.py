#!/usr/bin/env python3
"""Render the Lead slot-2 News Image 5 Dec 2026 entry (1024x1024 PNG).
Fresh build, written in this session. Draws with Pillow at build time only.
The grader entrypoint (main.py) copies the bundled entry.png; this file is
the drawing program, kept in the repo for reproducibility.
Palette: warm cream paper, deep forest-green masthead, ochre accents.
Grammar follows the News 4 Dec final top-3 winners (see STUDY-NEWS4-TOP3.md):
masthead + ticker, numbered strip with scene badges, hero trio of composed
scenes, 12 numbered card scenes with the key number inside the scene,
numbered-pin map + printed key, ALSO list, DATE CHECK footer, legend, UTC line.
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W = H = 1024

PAPER = (247, 241, 222)      # warm cream
PAPER2 = (255, 253, 244)     # card cream
INK = (26, 26, 26)
GREEN = (31, 77, 58)         # deep forest green
GREEN_D = (20, 53, 39)
GREEN_L = (46, 107, 79)
OCHRE = (201, 138, 27)
OCHRE_L = (232, 178, 80)
RED = (179, 39, 30)
RED_D = (140, 28, 22)
MUTED = (107, 98, 82)
LINE = (31, 77, 58)
SEA = (223, 233, 226)        # pale sea for the map panel
LAND = (47, 107, 79)         # land green
NIGHT = (18, 32, 54)         # hero 1 night sky
DUSK = (196, 122, 48)        # hero 2 desert dusk
SKY3 = (214, 226, 232)       # hero 3 pale sky
FLAME = (255, 176, 32)       # candle flame (distinct, countable)
CROSS = (250, 248, 240)      # hero 2 crosses (white)


def F(name, size):
    return ImageFont.truetype(os.path.join(HERE, "fonts", name), size)


SERIF_B = lambda s: F("NotoSerifDisplay-Bold.ttf", s)
SERIF_X = lambda s: F("NotoSerifDisplay-Black.ttf", s)
SERIF = lambda s: F("NotoSerif-Bold.ttf", s)
SANS_B = lambda s: F("NotoSans-Bold.ttf", s)
SANS = lambda s: F("NotoSans-Regular.ttf", s)
SANS_X = lambda s: F("NotoSans-Black.ttf", s)


def wrap(d, text, font, max_w):
    """Greedy word wrap to max_w pixels; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(d, xy, s, font, fill=INK, anchor="la"):
    d.text(xy, s, font=font, fill=fill, anchor=anchor)


def rrect(d, box, fill=None, outline=None, width=1, radius=4):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def chip(d, xy, s, font, bg, fg=(255, 253, 244)):
    """Small rounded label; xy = top-left; returns width used."""
    w = int(d.textlength(s, font=font)) + 10
    h = font.size + 6
    rrect(d, [xy[0], xy[1], xy[0] + w, xy[1] + h], fill=bg, radius=3)
    d.text((xy[0] + 5, xy[1] + 3), s, font=font, fill=fg)
    return w


def disc(d, cx, cy, n, r=11, bg=RED, fg=(255, 253, 244), font=None):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=bg, outline=(255, 253, 244), width=2)
    f = font or SANS_X(13)
    d.text((cx, cy), str(n), font=f, fill=fg, anchor="mm")


def banner(d, box, s, font, bg, fg=(255, 253, 244)):
    """In-scene status banner across the bottom of a scene box."""
    x0, y0, x1, y1 = box
    d.rectangle([x0, y1 - font.size - 8, x1, y1], fill=bg)
    d.text((x0 + 6, y1 - font.size - 6), s, font=font, fill=fg)


# ---------------------------------------------------------------- layout
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, W - 1, H - 1], outline=GREEN, width=4)

# ---- masthead (0..94) ------------------------------------------------
d.rectangle([4, 4, W - 5, 94], fill=GREEN)
d.text((18, 12), "THE WORLD IN ONE PAGE  ·  NEWS IMAGE", font=SANS_B(13),
       fill=OCHRE_L)
d.text((18, 30), "SATURDAY, IN FULL", font=SERIF_X(46), fill=(247, 241, 222))
d.text((838, 36), "5 DECEMBER 2026", font=SERIF_X(30), fill=(247, 241, 222), anchor="ra")
d.text((838, 72), "SATURDAY  ·  THE DAY'S NEWS, DRAWN", font=SANS_B(11), fill=OCHRE_L, anchor="ra")
d.text((1008, 8), "41", font=SERIF_X(38), fill=(247, 241, 222), anchor="ra")
d.text((1008, 52), "STORIES", font=SANS_B(12), fill=OCHRE_L, anchor="ra")
d.text((1008, 70), "13 PLACES - 1 DAY", font=SANS_B(10), fill=(247, 241, 222), anchor="ra")
d.line([4, 94, W - 5, 94], fill=OCHRE, width=3)

# ---- headline ticker (94..116) ---------------------------------------
tick = ("1 UKRAINE 12 · 2 REKO DIQ 8 · 3 HASAN EXECUTED · 4 FUJIAN 26 · "
        "5 F-16 CLAIM · 6 TANKER 5 · 7 GAMBIA VOTES · 8 NIGERIA 50+ · "
        "9 GAZA FLOOD · 10 FARASAN · 11 QASSEM · 12 MI6 AI · "
        "13 NVIDIA 260 · 14 FAA · 15 TIANWEN-2")
_tf = SANS_B(11)
for _sz in (11, 10, 9):
    _tf = SANS_B(_sz)
    if d.textlength(tick, font=_tf) <= 998:
        break
d.text((12, 101), tick, font=_tf, fill=GREEN_D)

# ---- numbers strip (116..160) ----------------------------------------
STRIP = [
    (1, "12", "UKRAINE DEAD"),
    (2, "8", "REKO DIQ KILLED"),
    (4, "26", "FUJIAN DEAD"),
    (8, "50+", "NIGERIA DEAD"),
    (7, "1,146,474", "GAMBIA VOTERS"),
    (13, "260", "HUANG: 'DON'T RECALL'"),
]
d.rectangle([4, 116, W - 5, 160], fill=PAPER2, outline=GREEN, width=1)
cw = (W - 10) // 6
for i, (sc, num, lab) in enumerate(STRIP):
    x0 = 4 + i * cw
    if i:
        d.line([x0, 120, x0, 156], fill=(200, 190, 160), width=1)
    disc(d, x0 + 16, 138, sc, r=10, bg=GREEN, font=SANS_X(11))
    d.text((x0 + 32, 122), num, font=SANS_X(24), fill=RED_D)
    d.text((x0 + 32, 148), lab, font=SANS_B(10), fill=INK)

# ---- hero trio (160..364) --------------------------------------------
HX = [8, 347, 686]
HW = 330
HY0, HY1 = 160, 278   # scene band


def hero(x0, n, cert, cert_bg, headline, deck, why, scene_fn):
    d.rectangle([x0, HY0, x0 + HW, HY1], outline=GREEN, width=1)
    scene_fn(x0, HY0, x0 + HW, HY1)
    disc(d, x0 + 16, HY0 + 16, n, r=13, bg=RED, font=SANS_X(14))
    f = SANS_B(10)
    cw = int(d.textlength(cert, font=f)) + 10
    rrect(d, [x0 + HW - cw - 6, HY0 + 6, x0 + HW - 6, HY0 + 6 + f.size + 6],
          fill=cert_bg, radius=3)
    d.text((x0 + HW - cw - 1, HY0 + 9), cert, font=f, fill=(255, 253, 244))
    y = HY1 + 6
    for ln in wrap(d, headline, SERIF(18), HW - 4):
        d.text((x0 + 2, y), ln, font=SERIF(18), fill=INK)
        y += 21
    for ln in wrap(d, deck, SANS(11), HW - 4):
        d.text((x0 + 2, y), ln, font=SANS(11), fill=(60, 56, 48))
        y += 13
    for ln in wrap(d, why, SANS_B(10), HW - 4)[:2]:
        d.text((x0 + 2, y + 1), ln, font=SANS_B(10), fill=GREEN_D)
        y += 12


def scene_ukraine(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=NIGHT)
    for sx, sy in [(x0 + 20, y0 + 12), (x0 + 90, y0 + 8), (x0 + 170, y0 + 16),
                   (x0 + 250, y0 + 10), (x0 + 300, y0 + 20), (x0 + 130, y0 + 24)]:
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(247, 241, 222))
    # Kyiv skyline silhouette + golden dome
    d.rectangle([x0, y0 + 62, x1, y1], fill=(24, 44, 70))
    for bx, bw, bh in [(x0 + 8, 34, 56), (x0 + 48, 26, 74), (x0 + 80, 40, 48),
                       (x0 + 250, 30, 66), (x0 + 286, 36, 58)]:
        d.rectangle([bx, y1 - 42 - bh, bx + bw, y1 - 42], fill=(13, 24, 42))
        for wy in range(y1 - 42 - bh + 8, y1 - 48, 12):
            for wx in range(bx + 5, bx + bw - 5, 10):
                d.rectangle([wx, wy, wx + 4, wy + 5], fill=OCHRE_L)
    d.pieslice([x0 + 128, y0 + 46, x0 + 172, y0 + 90], 180, 360, fill=OCHRE)
    d.rectangle([x0 + 128, y0 + 68, x0 + 172, y1 - 42], fill=(13, 24, 42))
    # dam wall, right, with closed road sign
    d.rectangle([x0 + 210, y1 - 60, x1 - 6, y1 - 42], fill=(38, 56, 84))
    d.rectangle([x0 + 210, y1 - 60, x1 - 6, y1 - 54], fill=(60, 76, 100))
    # 12 candles, exactly 12, flames in FLAME
    base = y1 - 20
    for i in range(12):
        cx = x0 + 14 + i * 25
        d.rectangle([cx, base - 22, cx + 9, base], fill=(247, 241, 222),
                    outline=(200, 190, 160), width=1)
        d.ellipse([cx + 1, base - 32, cx + 8, base - 22], fill=FLAME)
    banner(d, (x0, y0, x1, y1), "12 CANDLES  ·  KANIV DAM ROAD CLOSED",
           SANS_B(11), RED_D)


def scene_reko(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=DUSK)
    d.ellipse([x0 + HW - 62, y0 + 8, x0 + HW - 18, y0 + 52], fill=(240, 200, 120))
    d.rectangle([x0, y0 + 78, x1, y1], fill=(120, 82, 44))
    # mine headframe
    d.line([x0 + 40, y0 + 78, x0 + 52, y0 + 20], fill=(60, 40, 20), width=4)
    d.line([x0 + 64, y0 + 78, x0 + 52, y0 + 20], fill=(60, 40, 20), width=4)
    d.line([x0 + 42, y0 + 46, x0 + 62, y0 + 46], fill=(60, 40, 20), width=3)
    # tents
    for tx in (x0 + 110, x0 + 170, x0 + 230):
        d.polygon([(tx, y0 + 52), (tx + 34, y0 + 78), (tx + 68, y0 + 78)],
                  fill=(90, 64, 34), outline=(60, 40, 20))
    # fence
    for fx in range(x0 + 6, x1 - 6, 18):
        d.line([fx, y0 + 78, fx, y0 + 66], fill=(60, 40, 20), width=2)
    d.line([x0, y0 + 68, x1, y0 + 68], fill=(60, 40, 20), width=2)
    # 8 white crosses, exactly 8
    base = y1 - 20
    for i in range(8):
        cx = x0 + 22 + i * 38
        d.rectangle([cx - 2, base - 18, cx + 2, base], fill=CROSS)
        d.rectangle([cx - 8, base - 13, cx + 8, base - 9], fill=CROSS)
    banner(d, (x0, y0, x1, y1), "8 KILLED  ·  ~24 HOSTAGES", SANS_B(11), RED_D)


def scene_hasan(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=SKY3)
    d.rectangle([x0, y0 + 88, x1, y1], fill=(120, 128, 112))
    # US flag on pole (left)
    d.line([x0 + 24, y0 + 12, x0 + 24, y1 - 20], fill=(60, 56, 48), width=4)
    d.rectangle([x0 + 28, y0 + 12, x0 + 96, y0 + 44], fill=(179, 39, 30))
    for sy in range(y0 + 12, y0 + 44, 5):
        d.rectangle([x0 + 28, sy, x0 + 96, sy + 2], fill=(247, 241, 222))
    d.rectangle([x0 + 28, y0 + 12, x0 + 58, y0 + 28], fill=(31, 77, 58))
    # Fort Hood gate pillars + sign (centre, narrowed so the clock clears it)
    d.rectangle([x0 + 124, y0 + 40, x0 + 140, y1 - 20], fill=(90, 84, 72))
    d.rectangle([x0 + 252, y0 + 40, x0 + 268, y1 - 20], fill=(90, 84, 72))
    d.rectangle([x0 + 140, y0 + 40, x0 + 252, y0 + 56], fill=GREEN)
    d.text((x0 + 196, y0 + 44), "FORT HOOD", font=SANS_X(11),
           fill=(247, 241, 222), anchor="ma")
    # clock 13:17, top-right, fully clear of the bottom banner
    cx, cy, r = x0 + 296, y0 + 50, 16
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 253, 244),
              outline=INK, width=2)
    d.line([cx, cy, cx + 5, cy - 11], fill=INK, width=2)   # hour ~1
    d.line([cx, cy, cx + 10, cy + 4], fill=INK, width=2)   # minute ~17
    d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=INK)
    # firing squad: 5 soldiers, exactly 5, standing on the ground in front
    # of the gate (canon H3: 5 tentara). Uniform (34, 52, 38), distinct
    # from the gate green and the flag canton, so the count is checkable.
    for sx in (46, 100, 154, 208, 262):
        cx2 = x0 + sx
        d.ellipse([cx2 - 6, y1 - 62, cx2 + 6, y1 - 50], fill=(60, 48, 36))
        d.pieslice([cx2 - 6, y1 - 62, cx2 + 6, y1 - 50], 180, 360,
                   fill=(34, 52, 38))
        d.rectangle([cx2 - 7, y1 - 50, cx2 + 7, y1 - 20], fill=(34, 52, 38))
        d.line([cx2 + 7, y1 - 46, cx2 + 14, y1 - 26], fill=(30, 28, 26),
               width=2)
    banner(d, (x0, y0, x1, y1), "13:17 CST  ·  FIRST SINCE 1961", SANS_B(11), GREEN_D)


hero(HX[0], 1, "CONFIRMED", GREEN,
     "RUSSIA HITS KYIV AND KANIV — 12 DEAD",
     "Overnight + Saturday attack; 25 cruise missiles downed, 123 drones. "
     "Kaniv dam road closed. (Reuters)",
     "WHY IT MATTERS: Kyiv's grid hit again as winter bites.",
     scene_ukraine)
hero(HX[1], 2, "CONFIRMED", GREEN,
     "GUNMEN STORM REKO DIQ CAMP — 8 KILLED",
     "8 hostages killed: 1 Australian, 2 South African, 5 Pakistani; ~24 held. "
     "Barrick suspends work. (AP)",
     "WHY IT MATTERS: A flagship mine, shut by an insurgent attack.",
     scene_reko)
hero(HX[2], 3, "OFFICIAL", GREEN_D,
     "HASAN EXECUTED BY FIRING SQUAD",
     "Nidal Hasan dies 13:17 CST at Fort Hood — first US military execution "
     "since 1961. He killed 13 there in 2009.",
     "WHY IT MATTERS: The sentence is carried out, 17 years on.",
     scene_hasan)

# ---- 12 card scenes (372..664) ---------------------------------------
CX = [8, 262, 516, 770]
CW = 246
CY = [372, 472, 572]
CH = 92
SH = 48  # scene height inside card


def card(x0, y0, n, cert, cert_bg, headline, deck, scene_fn):
    d.rectangle([x0, y0, x0 + CW, y0 + CH], fill=PAPER2, outline=GREEN, width=1)
    scene_fn(x0, y0, x0 + CW, y0 + SH)
    d.rectangle([x0, y0, x0 + CW, y0 + SH], outline=GREEN, width=1)
    disc(d, x0 + 12, y0 + 12, n, r=9, bg=RED, font=SANS_X(10))
    f = SANS_B(8)
    cw = int(d.textlength(cert, font=f)) + 8
    rrect(d, [x0 + CW - cw - 4, y0 + 4, x0 + CW - 4, y0 + 4 + f.size + 5],
          fill=cert_bg, radius=3)
    d.text((x0 + CW - cw, y0 + 6), cert, font=f, fill=(255, 253, 244))
    y = y0 + SH + 3
    for ln in wrap(d, headline, SANS_B(12), CW - 8)[:2]:
        d.text((x0 + 4, y), ln, font=SANS_B(12), fill=INK)
        y += 14
    for ln in wrap(d, deck, SANS(10), CW - 8)[:2]:
        d.text((x0 + 4, y), ln, font=SANS(10), fill=(60, 56, 48))
        y += 12


def sc_fujian(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(30, 28, 26))
    d.pieslice([x0 + 55, y0 + 2, x1 - 55, y1 + 46], 180, 360, fill=(52, 48, 44))
    d.rectangle([x0 + 96, y1 - 26, x0 + 150, y1 - 8], fill=(90, 84, 72))
    for wx in range(x0 + 100, x0 + 148, 12):
        d.rectangle([wx, y1 - 23, wx + 7, y1 - 15], fill=OCHRE_L)
    for fx, fh in [(x0 + 160, 18), (x0 + 176, 26), (x0 + 192, 14)]:
        d.polygon([(fx, y1 - 8), (fx + 6, y1 - 8 - fh), (fx + 12, y1 - 8)],
                  fill=FLAME)
    d.text((x1 - 8, y0 + 20), "26", font=SANS_X(30), fill=OCHRE_L, anchor="ra")


def sc_f16(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(140, 180, 205))
    d.ellipse([x0 + 180, y0 + 4, x0 + 210, y0 + 26], fill=(247, 241, 222))
    d.polygon([(x0 + 40, y0 + 26), (x0 + 120, y0 + 20), (x0 + 150, y0 + 26),
               (x0 + 120, y0 + 32), (x0 + 40, y0 + 32)], fill=(60, 64, 70))
    d.polygon([(x0 + 120, y0 + 20), (x0 + 138, y0 + 8), (x0 + 146, y0 + 20)],
              fill=(60, 64, 70))
    d.pieslice([x0 + 180, y0 + 8, x0 + 216, y0 + 34], 180, 360, fill=(179, 39, 30))
    d.line([x0 + 184, y0 + 22, x0 + 190, y0 + 40], fill=INK, width=1)
    d.line([x0 + 212, y0 + 22, x0 + 206, y0 + 40], fill=INK, width=1)
    d.text((x0 + 8, y1 - 16), "CAUSE UNCONFIRMED", font=SANS_B(10), fill=RED_D)


def sc_tanker(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(120, 165, 190))
    d.rectangle([x0, y0 + 30, x1, y1], fill=(70, 110, 135))
    d.rectangle([x0 + 30, y0 + 12, x0 + 200, y0 + 34], fill=(90, 40, 36))
    for cx in range(x0 + 36, x0 + 196, 20):
        d.rectangle([cx, y0 + 14, cx + 14, y0 + 26], fill=(201, 138, 27))
    d.polygon([(x0 + 200, y0 + 12), (x0 + 216, y0 + 22), (x0 + 216, y0 + 34),
               (x0 + 200, y0 + 34)], fill=(60, 40, 36))
    d.text((x0 + 108, y0 + 30), "5", font=SANS_X(26), fill=(247, 241, 222),
           anchor="ma")
    d.text((x0 + 8, y1 - 16), "IRGC CLAIM", font=SANS_B(10), fill=(247, 241, 222))


def sc_gambia(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(232, 222, 190))
    d.rectangle([x0 + 30, y0 + 12, x0 + 110, y1 - 4], fill=GREEN)
    d.rectangle([x0 + 46, y0 + 4, x0 + 94, y0 + 14], fill=(247, 241, 222),
                outline=INK, width=1)
    d.text((x0 + 70, y0 + 15), "VOTE", font=SANS_X(11), fill=(247, 241, 222),
           anchor="ma")
    for i, px in enumerate(range(x0 + 140, x0 + 220, 16)):
        d.ellipse([px, y0 + 26, px + 10, y0 + 36], fill=(120, 90, 60))
        d.rectangle([px, y0 + 36, px + 10, y1 - 6], fill=(90, 70, 50))
    d.text((x0 + 70, y0 + 29), "1,146,474", font=SANS_X(10), fill=(247, 241, 222), anchor="ma")


def sc_nigeria(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(196, 150, 90))
    for hx in (x0 + 20, x0 + 90, x0 + 160):
        d.polygon([(hx, y0 + 14), (hx + 34, y0 + 34), (hx + 68, y0 + 34)],
                  fill=(120, 80, 40), outline=(70, 45, 20))
        d.rectangle([hx + 8, y0 + 34, hx + 60, y1 - 4], fill=(150, 105, 55))
    d.text((x1 - 8, y0 + 20), "50+", font=SANS_X(26), fill=RED_D, anchor="ra")


def sc_gaza(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(110, 150, 180))
    d.rectangle([x0, y0 + 26, x1, y1], fill=(70, 110, 150))
    for tx in (x0 + 16, x0 + 96, x0 + 176):
        d.polygon([(tx, y0 + 8), (tx + 26, y0 + 30), (tx + 52, y0 + 30)],
                  fill=(247, 241, 222), outline=(90, 90, 80))
    for rx in range(x0 + 10, x1 - 10, 22):
        d.line([rx, y0 + 4, rx - 4, y0 + 16], fill=(200, 215, 230), width=1)
    d.text((x1 - 8, y1 - 28), "1.4M", font=SANS_X(26), fill=(247, 241, 222),
           anchor="ra")


def sc_farasan(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(150, 180, 200))
    d.rectangle([x0, y0 + 30, x1, y1], fill=(80, 120, 150))
    for px in range(x0 + 20, x1 - 20, 24):
        d.line([px, y0 + 26, px, y0 + 40], fill=(70, 55, 40), width=3)
    d.rectangle([x0 + 12, y0 + 24, x1 - 12, y0 + 28], fill=(110, 85, 60))
    d.line([x0 + 200, y0 + 6, x0 + 120, y0 + 24], fill=RED, width=2)
    d.ellipse([x0 + 196, y0 + 2, x0 + 206, y0 + 12], fill=FLAME)
    d.text((x0 + 27, y0 + 6), "PIER HIT", font=SANS_B(10), fill=RED_D)


def sc_hezbollah(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(210, 205, 185))
    d.rectangle([x0 + 90, y0 + 18, x0 + 156, y1 - 4], fill=(90, 40, 36))
    d.rectangle([x0 + 96, y0 + 22, x0 + 150, y0 + 34], fill=(247, 241, 222))
    d.text((x0 + 123, y0 + 24), "QASSEM", font=SANS_X(10), fill=RED_D, anchor="ma")
    d.line([x0 + 92, y0 + 36, x0 + 84, y0 + 26], fill=INK, width=2)
    d.ellipse([x0 + 78, y0 + 20, x0 + 86, y0 + 28], fill=INK)
    d.rectangle([x0 + 20, y0 + 36, x0 + 70, y1 - 4], fill=(120, 110, 90))
    d.rectangle([x0 + 176, y0 + 36, x0 + 226, y1 - 4], fill=(120, 110, 90))


def sc_mi6(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(40, 50, 60))
    d.rectangle([x0 + 60, y0 + 6, x0 + 186, y0 + 38], fill=(20, 30, 40),
                outline=(120, 140, 150), width=2)
    d.text((x0 + 123, y0 + 10), "AI", font=SANS_X(24), fill=OCHRE_L, anchor="ma")
    d.polygon([(x0 + 24, y0 + 34), (x0 + 40, y0 + 10), (x0 + 56, y0 + 34)],
              fill=OCHRE)
    d.text((x0 + 40, y0 + 20), "!", font=SANS_X(12), fill=INK, anchor="ma")
    d.text((x1 - 8, y1 - 16), "HOTLINE", font=SANS_B(10), fill=(247, 241, 222),
           anchor="ra")


def sc_nvidia(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(30, 40, 36))
    d.rectangle([x0 + 86, y0 + 8, x0 + 160, y1 - 8], fill=(20, 60, 45),
                outline=OCHRE, width=2)
    for px in range(x0 + 94, x0 + 156, 12):
        d.line([px, y0 + 8, px, y0 + 2], fill=OCHRE, width=2)
        d.line([px, y1 - 8, px, y1 - 2], fill=OCHRE, width=2)
    d.text((x0 + 123, y0 + 12), "260", font=SANS_X(26), fill=OCHRE_L, anchor="ma")
    d.text((x0 + 8, y1 - 16), "138 + 122", font=SANS_B(11), fill=(247, 241, 222))


def sc_faa(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(25, 25, 30))
    for i, ry in enumerate(range(y0 + 6, y1 - 14, 9)):
        d.rectangle([x0 + 8, ry, x0 + 130, ry + 5],
                    fill=OCHRE_L if i % 3 else (90, 140, 100))
    d.text((x1 - 8, y0 + 20), "3,500+", font=SANS_X(24), fill=(255, 80, 60),
           anchor="ra")


def sc_tianwen(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(12, 16, 28))
    for sx, sy in [(x0 + 20, y0 + 8), (x0 + 90, y0 + 14), (x0 + 200, y0 + 6),
                   (x0 + 150, y0 + 20), (x0 + 60, y0 + 26)]:
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(247, 241, 222))
    d.ellipse([x0 + 130, y0 + 8, x0 + 190, y0 + 44], fill=(140, 130, 115))
    d.ellipse([x0 + 146, y0 + 18, x0 + 162, y0 + 30], fill=(110, 100, 88))
    d.rectangle([x0 + 30, y0 + 22, x0 + 52, y0 + 32], fill=(200, 190, 160))
    d.rectangle([x0 + 12, y0 + 25, x0 + 30, y0 + 29], fill=OCHRE)
    d.rectangle([x0 + 52, y0 + 25, x0 + 70, y0 + 29], fill=OCHRE)
    d.text((x1 - 8, y1 - 16), "2016 HO3", font=SANS_B(11), fill=(247, 241, 222),
           anchor="ra")


CARDS = [
    (4, "CONFIRMED", GREEN, "FUJIAN TUNNEL TRUCK FIRE — 26 DEAD",
     "Bus passengers; 22 died at the scene, 4 in hospital.", sc_fujian),
    (5, "CLAIM", RED, "IRAN CLAIMS ANOTHER F-16 DOWN",
     "Mehr retracts its claim; pilot safe; cause under investigation.", sc_f16),
    (6, "CLAIM", RED, "IRGC CLAIMS 5 TANKERS HIT",
     "Unverified; UKMTO: one tanker hit by a projectile off Fujairah.", sc_tanker),
    (7, "CONFIRMED", GREEN, "GAMBIA: 1,146,474 VOTE AT POLLS",
     "Barrow, 61, seeks a third term against 6 challengers.", sc_gambia),
    (8, "REPORTED", OCHRE, "GUNMEN KILL 50+ IN PLATEAU VILLAGES",
     "Five villages in Barkin Ladi; bodies evacuated.", sc_nigeria),
    (9, "REPORTED", OCHRE, "FLOODS SWAMP GAZA TENT CAMPS",
     "~1.4 million displaced; disaster declared.", sc_gaza),
    (10, "REPORTED", OCHRE, "HOUTHI MISSILE HITS FARASAN PIER",
     "Riyadh skyscrapers threatened; Saudi coalition retaliates.", sc_farasan),
    (11, "REPORTED", OCHRE, "QASSEM LAUNCHES POLITICAL DRIVE",
     "Protests explosives-case referral to the judiciary.", sc_hezbollah),
    (12, "REPORTED", OCHRE, "MI6 CHIEF WARNS ON AI WEAPONS",
     "Metreweli at Doha Forum proposes an AI hotline with China.", sc_mi6),
    (13, "CONFIRMED", GREEN, "HUANG: 'DON'T RECALL' 260 TIMES",
     "138× 'I don't recall' + 122× 'I do not know' in testimony.", sc_nvidia),
    (14, "CONFIRMED", GREEN, "FLIGHT CHAOS: 3,500+ CANCELLED",
     "Plus 2,000+ delayed after Friday's ~4h ground stop.", sc_faa),
    (15, "CONFIRMED", GREEN, "TIANWEN-2 SAMPLES ASTEROID 2016 HO3",
     "Smallest body ever sampled; craft returns in 2027.", sc_tianwen),
]
for i, (n, cert, cbg, hl, dk, fn) in enumerate(CARDS):
    card(CX[i % 4], CY[i // 4], n, cert, cbg, hl, dk, fn)

# ---- map + key + ALSO (668..912) --------------------------------------
d.text((8, 668), "WHERE IT HAPPENED — 13 PLACES", font=SANS_X(13), fill=GREEN_D)
d.text((408, 668), "KEY", font=SANS_X(13), fill=GREEN_D)
d.text((568, 668), "ALSO ON SATURDAY", font=SANS_X(13), fill=GREEN_D)
d.line([8, 686, 1016, 686], fill=GREEN, width=1)

MP = (8, 690, 400, 912)  # map panel
d.rectangle(MP, fill=SEA, outline=GREEN, width=1)
MX0, MY0, MX1, MY1 = MP
IX, IY, IW, IH = MX0 + 28, MY0 + 28, (MX1 - MX0) - 56, (MY1 - MY0) - 56
MS = min(IW / 360.0, IH / 144.0)
MW, MH = 360 * MS, 144 * MS
OX = IX + (IW - MW) / 2
OY = IY + (IH - MH) / 2


def proj(lon, lat):
    return (OX + (lon + 180) * MS, OY + (84 - lat) * MS)


with open(os.path.join(HERE, "data", "coast.json")) as fh:
    coast = json.load(fh)
for feat in coast["features"]:
    geom = feat["geometry"]
    lines = []
    if geom["type"] == "LineString":
        lines = [geom["coordinates"]]
    elif geom["type"] == "MultiLineString":
        lines = geom["coordinates"]
    for line in lines:
        pts = []
        for lon, lat in line:
            if lat < -60 or lat > 84:
                continue
            x, y = proj(lon, lat)
            x = min(max(x, MX0 + 2), MX1 - 2)
            y = min(max(y, MY0 + 2), MY1 - 2)
            pts.append((x, y))
        if len(pts) > 1:
            d.line(pts, fill=LAND, width=1)

PINS = {  # n: (lon, lat, disc_xy or None for on-point, label)
    1: (30.5, 50.4, (222, 754), "Kyiv — Ukraine 12"),
    2: (31.5, 49.7, (246, 754), "Kaniv — dam road closed"),
    3: (62.5, 29.0, (278, 764), "Reko Diq — Balochistan"),
    4: (-97.8, 31.1, None, "Fort Hood — Texas, US"),
    5: (120.2, 27.3, None, "Fuding — Fujian, China"),
    6: (56.5, 26.6, (264, 772), "Hormuz — Strait"),
    7: (-16.6, 13.5, None, "Banjul — Gambia"),
    8: (8.9, 9.5, None, "Barkin Ladi — Nigeria"),
    9: (34.5, 31.5, (244, 776), "Gaza — tent camps"),
    10: (41.8, 16.7, (236, 800), "Farasan — Red Sea"),
    11: (35.5, 33.9, (220, 776), "Beirut — Lebanon"),
    12: (51.5, 25.3, (276, 788), "Doha — Qatar"),
    13: (138.9, -4.1, None, "Wamena — Papua"),
}
for n, (lon, lat, disc_xy, _lab) in sorted(PINS.items()):
    px, py = proj(lon, lat)
    d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)  # true point
    if disc_xy is None:
        disc(d, int(px), int(py), n, r=8, bg=RED, font=SANS_X(10))
    else:
        dx, dy = disc_xy
        d.line([dx, dy, px, py], fill=RED, width=1)
        disc(d, dx, dy, n, r=8, bg=RED, font=SANS_X(10))

# printed key beside the map (x 408..560)
ky = 692
for n, (_lon, _lat, _dxy, lab) in sorted(PINS.items()):
    d.text((408, ky), str(n), font=SANS_X(11), fill=RED_D)
    d.text((424, ky), lab, font=SANS(10), fill=INK)
    ky += 17

# ALSO 16..41, two columns (x 568..1016)
ALSO = [
    (16, "PAPUA STILL 62", "officials"),
    (17, "ARAGHCHI: NO HORMUZ EXCEPTIONS", "Reuters"),
    (18, "CHINA ORBITAL WEAPON TEST", "Reuters"),
    (19, "EU EUR1.79BN OF EUR90BN LOAN", "EU"),
    (20, "SHADOW FLEET: 18 SHIPS/18 MO", "FR/UK"),
    (21, "FAKE MACRON TRANSCRIPT", "UK/FR"),
    (22, "RUSSIAN HELICOPTER, SENKAKU", "Japan"),
    (23, "PUTIN SKIPS G20; LAVROV LEADS", "Russia"),
    (24, "MERCOSUR: LULA MAY GO ALONE", "Brazil"),
    (25, "LAGARDE OFFERED WEF CHAIR", "WEF"),
    (26, "BILLIE HOLIDAY PARDONED", "US"),
    (27, "BELGIUM TALKS MONDAY", "Belgium"),
    (28, "AfD EYES FIRST STATE PREMIER", "Germany"),
    (29, "CHANNEL: 3 DEAD IN 2 DAYS", "UK"),
    (30, "NAURU: HIV TEST FOR FIJI VISITORS", "Nauru"),
    (31, "EBOLA >12,500 CASES, 6,166 DEAD", "Afr. CDC"),
    (32, "S. SUDAN VOTER ROLL 2,862,400", "S. Sudan"),
    (33, "CHESS: SINDAROV 5.5-3.5", "FIDE"),
    (34, "F1: HADJAR FIRST POLE", "F1"),
    (35, "CHELSEA 3–0 LIVERPOOL", "PL"),
    (36, "MARCHAND 400M MEDLEY RECORD", "Aquatics"),
    (37, "PALLISTER 3 SHORT-COURSE GOLDS", "Aquatics"),
    (38, "PRETORIUS 3-FORMAT CENTURY, 20", "cricket"),
    (39, "IRELAND WOMEN INTO WC 2027", "FIFA"),
    (40, "BITCOIN BELOW $41,000", "markets"),
    (41, "SHIVELUCH ERUPTS, ASH 10 KM", "Kamchatka"),
]
AF = SANS(9)
for i, (n, txt, src) in enumerate(ALSO):
    col = i // 13
    row = i % 13
    ax = 568 + col * 228
    ay = 692 + row * 17
    d.text((ax, ay), str(n), font=SANS_X(9), fill=RED_D)
    d.text((ax + 18, ay), txt, font=AF, fill=INK)
    sw = int(d.textlength("[" + src + "]", font=AF))
    d.text((ax + 222 - sw, ay), "[" + src + "]", font=AF, fill=MUTED)

# ---- footer (920..1016) ------------------------------------------------
d.rectangle([8, 920, 1016, 968], outline=RED, width=2)
d.text((16, 926), "DATE CHECK — NOT 5 DECEMBER, LEFT OUT:",
       font=SANS_X(11), fill=RED_D)
d.text((16, 942),
       "Spain election (29 Nov)  ·  KOSPI -5.01%  ·  Nasdaq  ·  US payrolls -6,000  ·  "
       "RBI 6.00%  ·  Bolton  ·  Yoon 30 to 23 yrs  ·  Tunisia 23+  ·  Sarov 5  ·  "
       "TSMC $265B - all 4 Dec.",
       font=SANS(10), fill=INK)
ly = 976
sq = 10
for i, (lab, col) in enumerate([("OFFICIAL", GREEN), ("CONFIRMED", GREEN_L),
                                ("REPORTED", OCHRE), ("CLAIM", RED)]):
    x = 16 + i * 120
    d.rectangle([x, ly, x + sq, ly + sq], fill=col)
    d.text((x + 14, ly - 1), lab, font=SANS_B(10), fill=INK)
d.text((520, ly - 1), "Pictures are drawings, not photos.",
       font=SANS(10), fill=MUTED)
d.text((16, 994), "UTC TIMELINE — 15:50 FRI Fujian tunnel fire  ·  08:00 Gambia polls open  ·  "
       "17:00 Gambia polls close  ·  19:17 Hasan executed (13:17 CST)  ·  "
       "12:30 Chelsea 3-0 Liverpool  ·  14:00 Hadjar first pole",
       font=SANS_B(10), fill=GREEN_D)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "entry.png")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if outdir:
        out = os.path.join(outdir, "entry.png")
    img.save(out, "PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
