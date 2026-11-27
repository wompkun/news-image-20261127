# draw.py — draws "The World in One Day — Friday 27 November 2026".
#
# A flat-vector newspaper front page, 1024x1024, rendered with Pillow
# from the news data in stories.py (imported as a module). No network,
# no downloaded assets: every glyph, icon, continent outline and pin
# is drawn in code. Run:  python3 draw.py   (writes entry.png here)
#
# Layout (y bands on a 1024x1024 page):
#   masthead 0-88 | red headline strip 94-126 | UTC strip 132-196 |
#   numbers strip 200-244 | 3 leads 252-372 | 10 pictures 378-562 |
#   world map 568-676 | briefs 682-930 | date check 936-988 | footer

import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import stories  # noqa: E402

W, H = 1024, 1024

PAPER = (251, 247, 238)
INK = (26, 26, 26)
RED = (200, 16, 46)
DARKRED = (150, 10, 34)
BLUE = (31, 78, 121)
GOLD = (184, 134, 11)
TEAL = (14, 110, 110)
GREEN = (34, 120, 60)
GREY = (110, 105, 95)
LIGHT = (238, 232, 219)
PANEL = (255, 255, 255)
SEA = (214, 230, 238)
LAND = (232, 222, 196)
LANDBORDER = (170, 155, 120)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(size, bold=False, serif=False):
    name = "DejaVuSerif-Bold.ttf" if serif else (
        "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines fitting max_w."""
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


def text_block(draw, x, y, text, fnt, max_w, fill=INK, leading=1.25,
               max_lines=None):
    """Draw wrapped text; returns the y just below the last line."""
    lines = wrap(draw, text, fnt, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def centre(draw, cx, y, text, fnt, fill=INK):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text,
              font=fnt, fill=fill)


def tag_chip(draw, x, y, tag, source):
    """Small tag chip: coloured box with the tag, then the source."""
    colours = {"REPORTED": BLUE, "OFFICIALS": TEAL, "CLAIM": GOLD,
               "FORECAST": GREEN, "DENIAL": DARKRED, "ONGOING": RED}
    col = colours.get(tag, GREY)
    f = font(10, bold=True)
    tw = draw.textlength(tag, font=f)
    draw.rounded_rectangle([x, y, x + tw + 10, y + 15], radius=3, fill=col)
    draw.text((x + 5, y + 2), tag, font=f, fill=(255, 255, 255))
    sf = font(10)
    draw.text((x + tw + 16, y + 2), source, font=sf, fill=GREY)
    return x + tw + 16 + draw.textlength(source, font=sf)


# ---------------------------------------------------------------- icons
# Flat-vector icons, each drawn inside a square of side s centred on
# (cx, cy). All primitives only; no images.

def _star(draw, cx, cy, r, fill):
    import math
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=fill)


def draw_icon(draw, kind, cx, cy, s, col):
    """Draw one flat icon of side s centred at (cx, cy)."""
    h = s / 2
    x0, y0, x1, y1 = cx - h, cy - h, cx + h, cy + h
    if kind == "globe":
        draw.ellipse([x0, y0, x1, y1], outline=col, width=max(2, s // 16))
        draw.ellipse([cx - h * 0.45, y0, cx + h * 0.45, y1], outline=col,
                     width=max(2, s // 20))
        draw.line([x0, cy, x1, cy], fill=col, width=max(2, s // 20))
        draw.arc([x0, y0 + h * 0.5, x1, y1 - h * 0.5], 200, 340, fill=col,
                 width=max(2, s // 20))
    elif kind == "factory":
        draw.rectangle([x0, y0 + h * 0.7, x1, y1], fill=col)
        draw.rectangle([x0 + h * 0.1, y0 + h * 0.25, x0 + h * 0.35, y0 + h * 0.7],
                       fill=col)
        draw.polygon([(x0 + h * 0.45, y0 + h * 0.7), (x0 + h * 0.7, y0 + h * 0.2),
                      (x0 + h * 0.95, y0 + h * 0.7)], fill=col)
        draw.rectangle([x0 + h * 0.15, y0 + h * 0.85, x0 + h * 0.35, y1 - h * 0.1],
                       fill=PAPER)
        draw.rectangle([x0 + h * 0.6, y0 + h * 0.85, x0 + h * 0.8, y1 - h * 0.1],
                       fill=PAPER)
    elif kind == "flame":
        draw.polygon([(cx, y0), (cx + h * 0.75, cy - h * 0.1),
                      (cx + h * 0.55, cy + h * 0.35), (cx + h * 0.85, y1),
                      (cx - h * 0.85, y1), (cx - h * 0.55, cy + h * 0.35),
                      (cx - h * 0.75, cy - h * 0.1)], fill=col)
        draw.polygon([(cx, cy + h * 0.2), (cx + h * 0.3, cy + h * 0.5),
                      (cx, y1 - h * 0.15), (cx - h * 0.3, cy + h * 0.5)],
                     fill=GOLD)
    elif kind == "jet":
        draw.polygon([(x0, cy), (cx, y0 + h * 0.2), (x1, cy),
                      (cx + h * 0.3, cy + h * 0.25), (cx, y1),
                      (cx - h * 0.3, cy + h * 0.25)], fill=col)
        draw.polygon([(cx - h * 0.15, cy - h * 0.3), (cx + h * 0.15, cy - h * 0.3),
                      (cx + h * 0.1, cy + h * 0.5), (cx - h * 0.1, cy + h * 0.5)],
                     fill=PAPER)
    elif kind == "ship":
        draw.polygon([(x0, cy + h * 0.2), (x1, cy + h * 0.2), (x1 - h * 0.2, y1),
                      (x0 + h * 0.2, y1)], fill=col)
        draw.rectangle([cx - h * 0.1, y0 + h * 0.2, cx + h * 0.1, cy + h * 0.2],
                       fill=col)
        draw.polygon([(cx + h * 0.1, y0 + h * 0.2), (cx + h * 0.1, cy),
                      (cx + h * 0.7, cy)], fill=col)
    elif kind == "court":
        draw.rectangle([x0, y0 + h * 0.15, x1, y0 + h * 0.3], fill=col)
        draw.polygon([(x0, y0 + h * 0.15), (cx, y0 - h * 0.5),
                      (x1, y0 + h * 0.15)], fill=col)
        for i in range(3):
            px = x0 + h * 0.25 + i * h * 0.55
            draw.rectangle([px, y0 + h * 0.35, px + h * 0.2, y1 - h * 0.25],
                           fill=col)
        draw.rectangle([x0, y1 - h * 0.25, x1, y1], fill=col)
    elif kind == "chart":
        draw.line([x0, y1, x1, y1], fill=col, width=max(2, s // 18))
        draw.line([x0, y1, x0, y0], fill=col, width=max(2, s // 18))
        bars = [0.35, 0.6, 0.45, 0.85]
        bw = s / 6
        for i, b in enumerate(bars):
            bx = x0 + h * 0.15 + i * (bw + h * 0.12)
            draw.rectangle([bx, y1 - b * s * 0.8, bx + bw, y1 - h * 0.1],
                           fill=col)
    elif kind == "satellite":
        draw.rectangle([cx - h * 0.25, cy - h * 0.25, cx + h * 0.25,
                        cy + h * 0.25], fill=col)
        draw.rectangle([x0, cy - h * 0.35, cx - h * 0.3, cy + h * 0.35],
                       fill=col)
        draw.rectangle([cx + h * 0.3, cy - h * 0.35, x1, cy + h * 0.35],
                       fill=col)
        draw.line([cx - h * 0.25, cy - h * 0.25, cx - h * 0.55, y0],
                  fill=col, width=max(2, s // 18))
        draw.ellipse([cx - h * 0.62, y0 - h * 0.14, cx - h * 0.42, y0 + h * 0.06],
                     fill=col)
    elif kind == "ball":
        draw.ellipse([x0, y0, x1, y1], outline=col, width=max(2, s // 16))
        _star(draw, cx, cy, h * 0.35, col)
        for ang in (0, 72, 144, 216, 288):
            import math
            a = math.radians(ang - 90)
            px, py = cx + h * 0.62 * math.cos(a), cy + h * 0.62 * math.sin(a)
            draw.line([cx, cy, px, py], fill=col, width=max(2, s // 22))
    elif kind == "shield":
        draw.polygon([(cx - h * 0.7, y0), (cx + h * 0.7, y0),
                      (cx + h * 0.7, cy), (cx, y1), (cx - h * 0.7, cy)],
                     fill=col)
        draw.line([cx - h * 0.35, cy, cx - h * 0.05, cy + h * 0.3,
                   cx + h * 0.4, cy - h * 0.35], fill=PAPER,
                  width=max(3, s // 14), joint="curve")
    elif kind == "rocket":
        draw.polygon([(cx, y0), (cx + h * 0.35, cy - h * 0.1),
                      (cx + h * 0.35, cy + h * 0.4), (cx, y1 - h * 0.2),
                      (cx - h * 0.35, cy + h * 0.4), (cx - h * 0.35, cy - h * 0.1)],
                     fill=col)
        draw.ellipse([cx - h * 0.14, cy - h * 0.35, cx + h * 0.14, cy - h * 0.05],
                     fill=PAPER)
        draw.polygon([(cx - h * 0.35, cy + h * 0.3), (cx - h * 0.6, y1),
                      (cx - h * 0.15, cy + h * 0.5)], fill=col)
        draw.polygon([(cx + h * 0.35, cy + h * 0.3), (cx + h * 0.6, y1),
                      (cx + h * 0.15, cy + h * 0.5)], fill=col)
    elif kind == "storm":
        draw.ellipse([x0 + h * 0.1, y0 + h * 0.2, x0 + h * 0.9, y0 + h * 0.8],
                     fill=col)
        draw.ellipse([x0 + h * 0.3, y0, x0 + h * 1.1, y0 + h * 0.7], fill=col)
        draw.polygon([(cx + h * 0.1, cy + h * 0.3), (cx - h * 0.2, y1),
                      (cx + h * 0.1, y1 - h * 0.25), (cx - h * 0.1, y1 + h * 0.2),
                      (cx + h * 0.35, cy + h * 0.45)], fill=GOLD)
    elif kind == "vote":
        draw.rectangle([x0 + h * 0.15, cy - h * 0.1, x1 - h * 0.15, y1],
                       fill=col)
        draw.rectangle([x0, cy - h * 0.35, x1, cy - h * 0.05], fill=col)
        draw.polygon([(cx - h * 0.1, y0), (cx + h * 0.3, y0 + h * 0.25),
                      (cx + h * 0.15, y0 + h * 0.25), (cx - h * 0.1, y0 + h * 0.2)],
                     fill=col)
    elif kind == "barrel":
        draw.rectangle([x0 + h * 0.2, y0, x1 - h * 0.2, y1], fill=col)
        draw.rectangle([x0 + h * 0.1, y0 + h * 0.2, x1 - h * 0.1, y0 + h * 0.35],
                       fill=col)
        draw.rectangle([x0 + h * 0.1, y1 - h * 0.35, x1 - h * 0.1, y1 - h * 0.2],
                       fill=col)
        draw.text((cx - draw.textlength("$", font=font(16, bold=True)) / 2,
                   cy - 8), "$", font=font(16, bold=True), fill=PAPER)
    elif kind == "chip":
        draw.rectangle([cx - h * 0.45, cy - h * 0.45, cx + h * 0.45,
                        cy + h * 0.45], fill=col)
        draw.rectangle([cx - h * 0.18, cy - h * 0.18, cx + h * 0.18,
                        cy + h * 0.18], fill=PAPER)
        for i in range(3):
            off = -h * 0.25 + i * h * 0.25
            draw.line([cx + off, y0, cx + off, cy - h * 0.45], fill=col,
                      width=max(2, s // 20))
            draw.line([cx + off, cy + h * 0.45, cx + off, y1], fill=col,
                      width=max(2, s // 20))
            draw.line([x0, cy + off, cx - h * 0.45, cy + off], fill=col,
                      width=max(2, s // 20))
            draw.line([cx + h * 0.45, cy + off, x1, cy + off], fill=col,
                      width=max(2, s // 20))
    elif kind == "train":
        draw.rounded_rectangle([x0, y0 + h * 0.1, x1, y1 - h * 0.1], radius=6,
                               fill=col)
        draw.rectangle([x0 + h * 0.2, y0 + h * 0.3, cx - h * 0.1, y0 + h * 0.65],
                       fill=PAPER)
        draw.rectangle([cx + h * 0.1, y0 + h * 0.3, x1 - h * 0.2, y0 + h * 0.65],
                       fill=PAPER)
        draw.ellipse([x0 + h * 0.25, y1 - h * 0.3, x0 + h * 0.55, y1],
                     fill=INK)
        draw.ellipse([x1 - h * 0.55, y1 - h * 0.3, x1 - h * 0.25, y1], fill=INK)
    elif kind == "crown":
        draw.polygon([(x0, y1), (x0, cy - h * 0.2), (cx - h * 0.4, cy + h * 0.2),
                      (cx, y0), (cx + h * 0.4, cy + h * 0.2),
                      (x1, cy - h * 0.2), (x1, y1)], fill=col)
    elif kind == "book":
        draw.polygon([(cx, y0 + h * 0.2), (x0, y0), (x0, y1 - h * 0.1),
                      (cx, y1 - h * 0.3), (x1, y1 - h * 0.1), (x1, y0),
                      (cx, y0 + h * 0.2)], fill=col)
        draw.line([cx, y0 + h * 0.2, cx, y1 - h * 0.3], fill=PAPER,
                  width=max(2, s // 20))
    elif kind == "phone":
        draw.rounded_rectangle([cx - h * 0.4, y0, cx + h * 0.4, y1], radius=5,
                               fill=col)
        draw.rectangle([cx - h * 0.28, y0 + h * 0.25, cx + h * 0.28,
                        y1 - h * 0.3], fill=PAPER)
        draw.ellipse([cx - h * 0.06, y1 - h * 0.22, cx + h * 0.06, y1 - h * 0.08],
                     fill=PAPER)
    elif kind == "star":
        _star(draw, cx, cy, h * 0.9, col)
    else:  # "dot" fallback: a plain bold disc with a star
        draw.ellipse([x0, y0, x1, y1], fill=col)
        _star(draw, cx, cy, h * 0.5, PAPER)


ICON_COLOURS = {"globe": BLUE, "factory": DARKRED, "flame": RED,
                "jet": BLUE, "ship": TEAL, "court": GOLD, "chart": GREEN,
                "satellite": BLUE, "ball": GREEN, "shield": DARKRED,
                "rocket": BLUE, "storm": TEAL, "vote": GOLD, "barrel": INK,
                "chip": BLUE, "train": TEAL, "crown": GOLD, "book": BLUE,
                "phone": INK, "star": GOLD, "dot": GREY}


# ------------------------------------------------------------- world map
# Simplified continent outlines in (lon, lat). Rough, hand-drawn —
# recognisable at a glance, not a survey. Projected equirectangular
# into the map box; pins come from stories.MAP_PINS as (n, lon, lat).

CONTINENTS = {
    "North America": [(-168, 66), (-140, 70), (-125, 71), (-110, 68),
                      (-95, 69), (-85, 66), (-80, 62), (-75, 58),
                      (-70, 45), (-75, 38), (-80, 32), (-85, 28),
                      (-90, 21), (-95, 18), (-100, 16), (-105, 20),
                      (-115, 28), (-125, 40), (-125, 48), (-135, 58),
                      (-155, 58), (-165, 60)],
    "South America": [(-80, 10), (-75, 5), (-70, 0), (-60, -5), (-50, -5),
                      (-40, -10), (-35, -15), (-40, -25), (-48, -28),
                      (-55, -35), (-65, -40), (-70, -50), (-73, -55),
                      (-75, -45), (-75, -30), (-78, -15), (-80, -5)],
    "Europe": [(-10, 36), (-5, 44), (0, 48), (-2, 50), (5, 53), (8, 57),
               (10, 59), (18, 56), (21, 55), (24, 58), (28, 60), (30, 62),
               (25, 65), (20, 68), (15, 70), (10, 68), (5, 60), (0, 55),
               (-5, 50), (-10, 43)],
    "Africa": [(-17, 15), (-15, 25), (-5, 35), (10, 37), (20, 32),
               (30, 31), (35, 28), (40, 15), (48, 11), (51, 10), (45, 0),
               (40, -10), (35, -20), (30, -30), (20, -35), (15, -30),
               (12, -18), (9, -5), (9, 4), (-8, 4), (-13, 8)],
    "Asia": [(30, 62), (40, 68), (60, 69), (80, 73), (100, 76), (120, 73),
             (140, 72), (160, 70), (178, 66), (170, 60), (160, 55),
             (150, 45), (142, 40), (135, 35), (127, 33), (120, 30),
             (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20),
             (80, 15), (75, 8), (70, 20), (60, 25), (55, 26), (50, 29),
             (45, 30), (40, 35), (35, 36), (30, 36)],
    "Australia": [(113, -22), (114, -30), (115, -35), (120, -34),
                  (129, -32), (135, -35), (140, -38), (145, -38),
                  (150, -37), (153, -32), (150, -25), (146, -19),
                  (142, -15), (136, -12), (132, -12), (126, -14),
                  (122, -17), (118, -20)],
}


def project(lon, lat, box):
    x0, y0, x1, y1 = box
    x = x0 + (lon + 170) / 360.0 * (x1 - x0)
    y = y0 + (75 - lat) / 130.0 * (y1 - y0)
    return x, y


def draw_map(draw, box):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=6, fill=SEA)
    for pts in CONTINENTS.values():
        poly = [project(lon, lat, box) for lon, lat in pts]
        draw.polygon(poly, fill=LAND, outline=LANDBORDER)
    # graticule: faint latitude lines every 30 degrees
    for lat in (-30, 0, 30, 60):
        _, gy = project(0, lat, box)
        draw.line([x0, gy, x1, gy], fill=(190, 205, 215), width=1)
    for n, lon, lat in stories.MAP_PINS:
        px, py = project(lon, lat, box)
        draw.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED,
                     outline=(255, 255, 255), width=2)
        label = str(n)
        f = font(9, bold=True)
        draw.text((px - draw.textlength(label, font=f) / 2, py - 5), label,
                  font=f, fill=(255, 255, 255))


# ------------------------------------------------------------- the page

def section_head(draw, x, y, text):
    f = font(13, bold=True)
    draw.text((x, y), text, font=f, fill=RED)
    draw.line([x, y + 18, x + draw.textlength(text, font=f) + 8, y + 18],
              fill=RED, width=2)
    return y + 24


def render():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    stories.validate()

    leads = [s for s in stories.STORIES if s["kind"] == "lead"]
    pics = [s for s in stories.STORIES if s["kind"] == "picture"]
    briefs = [s for s in stories.STORIES if s["kind"] == "brief"]

    # ---- masthead ------------------------------------------------------
    draw.rectangle([0, 0, W, 4], fill=RED)
    centre(draw, W // 2, 10, stories.TITLE, font(40, serif=True), INK)
    centre(draw, W // 2, 52, stories.DATE_LINE, font(13, bold=True), RED)
    meta = "%d STORIES \u00b7 %d REGIONS \u00b7 DRAWN IN CODE" % (
        stories.STORY_COUNT, len(stories.REGIONS))
    centre(draw, W // 2, 70, meta, font(10), GREY)
    draw.line([24, 88, W - 24, 88], fill=INK, width=2)

    # ---- red headline strip: the day's sharpest lead -------------------
    draw.rectangle([0, 94, W, 126], fill=RED)
    centre(draw, W // 2, 103, stories.HEADLINE_STRIP, font(19, bold=True),
           (255, 255, 255))

    # ---- UTC timeline --------------------------------------------------
    y = section_head(draw, 24, 132, "THE DAY IN UTC")
    slot_w = (W - 48) / len(stories.TIMELINE)
    for i, (t, event) in enumerate(stories.TIMELINE):
        sx = 24 + i * slot_w
        draw.line([sx + slot_w / 2, y + 4, sx + slot_w / 2, y + 12], fill=RED,
                  width=2)
        draw.ellipse([sx + slot_w / 2 - 4, y, sx + slot_w / 2 + 4, y + 8],
                     fill=RED)
        centre(draw, sx + slot_w / 2, y + 12, t, font(11, bold=True), RED)
        centre(draw, sx + slot_w / 2, y + 28, event, font(10), INK)
    draw.line([24, y + 4, W - 24, y + 4], fill=GREY, width=1)

    # ---- numbers strip -------------------------------------------------
    y = 200
    draw.rectangle([24, y, W - 24, y + 44], fill=INK)
    cell = (W - 48) / len(stories.NUMBERS_STRIP)
    for i, (value, label) in enumerate(stories.NUMBERS_STRIP):
        cx = 24 + cell * (i + 0.5)
        centre(draw, cx, y + 4, value, font(17, bold=True), (255, 255, 255))
        centre(draw, cx, y + 25, label, font(9), (200, 195, 185))
        if i:
            draw.line([24 + cell * i, y + 8, 24 + cell * i, y + 36],
                      fill=(90, 90, 90), width=1)

    # ---- 3 leads -------------------------------------------------------
    y = 252
    col_w = (W - 48 - 2 * 16) / 3
    for i, s in enumerate(leads):
        lx = 24 + i * (col_w + 16)
        draw.rounded_rectangle([lx, y, lx + col_w, y + 120], radius=6,
                               fill=PANEL, outline=(210, 204, 190))
        draw.text((lx + 12, y + 8), "%d" % s["n"], font=font(24, bold=True),
                  fill=RED)
        draw_icon(draw, s["icon"], lx + col_w - 26, y + 26, 36,
                  ICON_COLOURS.get(s["icon"], GREY))
        text_block(draw, lx + 44, y + 10, s["headline"], font(15, bold=True),
                   col_w - 88, leading=1.15, max_lines=2)
        text_block(draw, lx + 12, y + 50, s["body"], font(11), col_w - 24,
                   leading=1.25, max_lines=3)
        tag_chip(draw, lx + 12, y + 100, s["tag"], s["source"])

    # ---- 10 pictured stories ------------------------------------------
    y = section_head(draw, 24, 378, "THE DAY IN PICTURES  \u00b7  4\u201313")
    cell_w = (W - 48 - 4 * 10) / 5
    cell_h = 76
    for i, s in enumerate(pics):
        row, col = divmod(i, 5)
        px = 24 + col * (cell_w + 10)
        py = y + row * (cell_h + 8)
        draw.rounded_rectangle([px, py, px + cell_w, py + cell_h], radius=5,
                               fill=PANEL, outline=(210, 204, 190))
        nf = font(13, bold=True)
        draw.text((px + 8, py + 7), "%d" % s["n"], font=nf, fill=RED)
        nx = px + 8 + draw.textlength("%d" % s["n"], font=nf) + 5
        text_block(draw, nx, py + 8, s["headline"], font(11, bold=True),
                   cell_w - (nx - px) - 8, leading=1.15, max_lines=2)
        draw_icon(draw, s["icon"], px + 19, py + 45, 22,
                  ICON_COLOURS.get(s["icon"], GREY))
        text_block(draw, px + 34, py + 34, s["body"], font(10), cell_w - 42,
                   leading=1.2, max_lines=2)
        tag_chip(draw, px + 8, py + cell_h - 16, s["tag"], s["source"])

    # ---- world map -----------------------------------------------------
    y = section_head(draw, 24, 568, "WHERE IT HAPPENED")
    draw_map(draw, (24, y, W - 24, y + 84))

    # ---- briefs --------------------------------------------------------
    y = section_head(draw, 24, 682, "ALSO ON FRIDAY 27 NOVEMBER  \u00b7  14\u2013%d"
                     % stories.STORY_COUNT)
    col_w = (W - 48 - 24) / 2
    per_col = (len(briefs) + 1) // 2
    bf = font(11)
    for col in range(2):
        bx = 24 + col * (col_w + 24)
        by = y
        for s in briefs[col * per_col:(col + 1) * per_col]:
            num = "%d." % s["n"]
            draw.text((bx, by), num, font=font(11, bold=True), fill=RED)
            nx = bx + draw.textlength(num, font=font(11, bold=True)) + 5
            line = "%s \u2014 %s, %s" % (s["headline"], s["tag"], s["source"])
            text_block(draw, nx, by, line, bf, col_w - (nx - bx),
                       leading=1.2, max_lines=1)
            by += 16

    # ---- date check ----------------------------------------------------
    y = 936
    draw.rectangle([24, y, W - 24, y + 52], fill=LIGHT, outline=RED, width=1)
    draw.text((36, y + 6), "DATE CHECK", font=font(11, bold=True), fill=RED)
    left = "LEFT OUT (before 27 Nov): " + "; ".join(stories.DATE_CHECK_LEFT_OUT)
    text_block(draw, 36, y + 22, left, font(10), W - 72, leading=1.25,
               max_lines=1)
    nyet = "NOT YET (due after 27 Nov): " + "; ".join(stories.DATE_CHECK_NOT_YET)
    text_block(draw, 36, y + 37, nyet, font(10), W - 72, leading=1.25,
               max_lines=1)

    # ---- footer --------------------------------------------------------
    draw.line([24, 994, W - 24, 994], fill=INK, width=1)
    centre(draw, W // 2, 998, stories.LEGEND_LINE, font(9), GREY)
    centre(draw, W // 2, 1010, stories.SOURCES_LINE, font(9), GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    size = os.path.getsize(out)
    print("entry.png: %d bytes, %dx%d, %d stories "
          "(%d leads + %d pictured + %d briefs)"
          % (size, W, H, len(stories.STORIES), len(leads), len(pics),
             len(briefs)))
    return out


if __name__ == "__main__":
    render()
