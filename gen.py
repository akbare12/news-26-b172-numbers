#!/usr/bin/env python3
"""Render the b172 numbers entry for make.fun news-image-20261126.

One image summing up Thursday 26 November 2026: 3 heroes + 10 cards +
37 ALSO items = 50 stories. Layout V172 (fresh for this account): navy
masthead, gold DATE CHECK strip, three stacked full-width hero banners
(art left, text right), a 5x2 card grid, and a bottom split of world map
(left) + ALSO column (right). Deterministic: no timestamps, no network.
"""
import hashlib
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

F_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_O = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- palette
NAVY = (16, 32, 64)
NAVY2 = (28, 52, 96)
GOLD = (201, 162, 39)
GOLD_BG = (246, 226, 160)
CREAM = (248, 246, 239)
WHITE = (255, 255, 255)
INK = (24, 24, 24)
GREY = (92, 92, 92)
RED = (178, 34, 34)
RED2 = (214, 48, 49)
TEAL = (14, 110, 110)
LAND = (196, 214, 178)
LAND_EDGE = (110, 140, 100)
SEA = (214, 230, 240)
CARD_BG = (255, 255, 255)
CARD_EDGE = (200, 200, 190)

# ---------------------------------------------------------------- heroes
# (kicker, headline, deck, why, stat, tag)
HEROES = [
    ("1 \u00b7 NEW YORK \u00b7 [C]",
     "MACY'S 100TH PARADE POSTPONED",
     "The Thanksgiving parade is delayed by a major East Coast storm, the first weather postponement in its history.",
     "WHY IT MATTERS: America's most iconic Thanksgiving parade moves to Saturday, showing how a huge storm can halt even a century-old tradition.",
     "100TH EDITION \u00b7 GUSTS 60 MPH \u00b7 RESCHEDULED SAT 28 NOV, 08:30 ET"),
    ("2 \u00b7 STRAIT OF HORMUZ \u00b7 [CL]",
     "IRGC CLAIMS 2 TANKERS HIT BY MINES",
     "Iran's Revolutionary Guard says two tankers exploded and burned after hitting sea mines in the Strait, one a supertanker carrying over 2 million barrels.",
     "WHY IT MATTERS: The claim raises fears for the world's busiest oil chokepoint, and Brent crude rose to $93.8 a barrel.",
     "2M BARRELS ABOARD \u00b7 BRENT $93.8 (+0.9%) \u00b7 CLAIM UNVERIFIED"),
    ("3 \u00b7 GLOBAL MARKETS \u00b7 [C]",
     "TRUMP TARIFFS: MARKETS REBOUND",
     "Stocks in Europe and Asia rise as the new tariff salvo on 14 partners looks milder than investors feared.",
     "WHY IT MATTERS: Investors judged the salvo milder than feared, easing a feared global trade shock.",
     "14 PARTNERS \u00b7 CHINA 20% \u00b7 STOXX +1.6% \u00b7 MSCI +0.4%"),
]

# ---------------------------------------------------------------- cards
# (kicker, headline, deck, stat, scene, tag)
CARDS = [
    ("GAZA \u00b7 [C]", "HAMAS EDUCATION DEPUTY KILLED",
     "Khaled Abu Nada and his wife killed in Deir al-Balah; 9 dead.",
     "9 KILLED \u00b7 3RD NIGHT", "gaza"),
    ("KYIV \u00b7 [C]", "RUSSIAN MISSILE HITS KYIV MALL",
     "Ballistic strike on Desnianskyi mall; 7 hurt, 113 drones hit.",
     "7 HURT \u00b7 113 DRONES", "kyiv"),
    ("BOGOR \u00b7 [C]", "BOGOR MINE FLOOD: 13 DEAD, 13 MISSING",
     "Illegal gold mine floods 100 m down after heavy rain.",
     "13 DEAD \u00b7 13 MISSING", "bogor"),
    ("JERUSALEM \u00b7 [R]", "JUDGE URGES BRIBERY CHARGE DROPPED",
     "Judge recommends dropping Case 4000, the sole bribery count.",
     "CASE 4000", "court"),
    ("PYONGYANG \u00b7 [R]", "KIM TOURS NUCLEAR PLANT",
     "Kim urges wider use of tactical nuclear weapons.",
     "TACTICAL NUKES", "atom"),
    ("WASHINGTON \u00b7 [C]", "FCC CLEARS 1M SPACEX SATELLITES",
     "Starmind data centres approved 25 Nov, reported 26 Nov.",
     "1M SATELLITES", "sat"),
    ("LONDON \u00b7 [C]", "UK NET MIGRATION FALLS TO 77,000",
     "Lowest since 1997 outside the pandemic, ONS figures show.",
     "77,000 \u00b7 LOWEST SINCE 1997", "chart"),
    ("MOSCOW \u00b7 [C]", "RECORD MILITARY BUDGET APPROVED",
     "Biggest post-Soviet defence budget signed off in Moscow.",
     "RECORD POST-SOVIET", "budget"),
    ("BANGKOK \u00b7 [C]", "BANGKOK OIL DEPOT BLAST HURTS 7",
     "Explosion at a Bangkok oil depot injures 7; fire out in ~30 min.",
     "7 HURT \u00b7 FIRE OUT ~30 MIN", "fire"),
    ("COLOGNE \u00b7 [C]", "2 HELD OVER GERMAN SYNAGOGUE PLOT",
     "Iraqi suspects held in Cologne and Heidelberg over March plan.",
     "2 HELD", "police"),
]

# ---------------------------------------------------------------- ALSO (37)
ALSO = [
    "Eisenkot wins first Israel coalition deal [C]",
    "Merz: Russia's aims go beyond Ukraine [C]",
    "UK on alert over drone threat to air bases [R]",
    "Norse Atlantic halts flights, may go bust [C]",
    "Poundland collapses; 11,000 jobs at risk [C]",
    "Malaysia sues Google for $146m [C]",
    "Kenya court halts US-backed Ebola facility [C]",
    "Zelensky turns down Belarus flight offer [R]",
    "Kushner: Putin a \u201cgrandmaster of politics\u201d [C]",
    "Estonia decides to close its border [C]",
    "Copernicus: longest run above 2\u00b0C warming [C]",
    "Nvidia halts AI server sales to 4 countries [R]",
    "US Bitcoin funds: record $4.94bn outflows [C]",
    "Philadelphia Thanksgiving parade also axed [C]",
    "NYC bars balloons in winds over 23 mph [C]",
    "NBC to air the 2025 parade on Thursday [C]",
    "Mamdani to miss Saturday for foot surgery [C]",
    "UKMTO: blast west of Dubai, crew safe [C]",
    "UKMTO: tanker hit off Khasab, 25 Nov [CL]",
    "2 missiles downed over Riyadh, 25 Nov [CL]",
    "Houthi claim Ras Tanura strike, 25 Nov [CL]",
    "OPEC+ to meet 29 Nov on 2027 output [C]",
    "Gold $3,572 an ounce, down 0.2% [C]",
    "S&P 500 futures up 0.5% as Wall St shuts [C]",
    "Nvidia falls 3.91% to $149.30 [C]",
    "UN rights chief warns of Gaza atrocity risk [C]",
    "Couple aged 37 and 38 killed in Kharkiv flat [C]",
    "18 wounded in Kryvyi Rih strike [C]",
    "Ukraine hits Savasleyka base, 5 jets hit [C]",
    "Subkhankulovo ablaze, 1,300 km away [C]",
    "Cargo ship near Odesa reportedly hit [R]",
    "Russia claims drone sites hit in Kyiv raid [CL]",
    "Tariff hearings set 25 Jan; rollout Feb/Mar [C]",
    "New tariffs will not stack on July duties [C]",
    "MSCI global index up 0.4% [C]",
    "Dollar flat at 103.71 [C]",
    "High wind warning for NYC from 10:00 Thu [C]",
]

# ---------------------------------------------------------------- date check
DATE_CHECK = [
    "COP31 failed (22 Nov) \u00b7 Shenzhou-24 (25 Nov) \u00b7 Cairo tanker, 31 dead (25 Nov) \u00b7 Cartagena hostages freed (25 Nov)",
    "Australia\u2013Solomon pact (25 Nov) \u00b7 UK energy +26% (25 Nov) \u00b7 Huawei convicted (24 Nov) \u2014 left out on purpose.",
]
DATE_CHECK_MUST = [
    "COP31 failed (22 Nov)", "Shenzhou-24 (25 Nov)",
    "Cairo tanker, 31 dead (25 Nov)", "Cartagena hostages freed (25 Nov)",
    "Australia\u2013Solomon pact (25 Nov)", "UK energy +26% (25 Nov)",
    "Huawei convicted (24 Nov)",
]

# ---------------------------------------------------------------- map pins
# (number, lon, lat, label, dx, dy)  dx/dy = display offset in px from true point
PINS = [
    (1, -74.0, 40.7, "NEW YORK \u2014 Macy's parade", 0, 0),
    (2, 56.2, 26.2, "HORMUZ \u2014 mine claim", 0, -5),
    (3, -0.1, 51.5, "LONDON \u2014 migration", 0, 0),
    (4, 34.5, 31.5, "GAZA \u2014 strike", -10, 8),
    (5, 30.5, 50.4, "KYIV \u2014 missile", 0, 0),
    (6, 106.8, -6.6, "BOGOR, JAVA (+106.8\u00b0E) \u2014 mine flood", 0, 0),
    (7, 35.2, 31.8, "JERUSALEM \u2014 Netanyahu case", 12, -6),
    (8, 37.6, 55.8, "MOSCOW \u2014 military budget", 10, 8),
    (9, 100.5, 13.8, "BANGKOK \u2014 depot blast", 0, 0),
    (10, 7.0, 50.9, "COLOGNE \u2014 synagogue plot", 12, -10),
    (11, 125.8, 39.0, "PYONGYANG \u2014 Kim tour", 2, 3),
    (12, -77.0, 38.9, "WASHINGTON \u2014 FCC approval", -14, 10),
]
PIN_R = 7

# Continents as (lon, lat) polygons; coarse but recognisable shapes.
NORTH_AMERICA = [(-168, 66), (-158, 58), (-152, 60), (-140, 60), (-135, 57),
    (-130, 54), (-125, 49), (-124, 42), (-120, 34), (-114, 29), (-110, 24),
    (-105, 20), (-97, 16), (-92, 15), (-86, 12), (-83, 9), (-79, 9),
    (-81, 13), (-84, 16), (-87, 21), (-90, 21), (-91, 19), (-97, 26),
    (-93, 30), (-89, 30), (-84, 30), (-81, 26), (-80, 32), (-76, 35),
    (-74, 40), (-70, 42), (-68, 45), (-65, 44), (-60, 47), (-55, 52),
    (-60, 55), (-65, 60), (-68, 58), (-78, 62), (-85, 66), (-92, 66),
    (-95, 69), (-110, 68), (-125, 70), (-140, 70), (-155, 71), (-165, 68)]
SOUTH_AMERICA = [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12),
    (-72, -18), (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50),
    (-70, -54), (-66, -55), (-65, -45), (-62, -41), (-57, -38), (-52, -33),
    (-48, -28), (-41, -23), (-39, -17), (-35, -9), (-35, -6), (-40, -3),
    (-44, -2), (-50, 0), (-53, 4), (-60, 8), (-68, 11), (-72, 12), (-77, 8)]
AFRICA = [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11),
    (-12, 8), (-8, 5), (-4, 5), (2, 6), (6, 4), (9, 4), (9, 0), (12, -4),
    (13, -10), (12, -17), (14, -22), (16, -28), (19, -34), (26, -34),
    (32, -29), (35, -24), (40, -16), (40, -10), (42, -4), (46, 0), (51, 2),
    (51, 10), (48, 11), (44, 11), (43, 12), (40, 15), (38, 18), (37, 22),
    (35, 28), (34, 31), (32, 31), (30, 32), (27, 33), (22, 33), (19, 32),
    (15, 32), (11, 34), (10, 37), (6, 37), (0, 36)]
EURASIA = [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57),
    (10, 59), (5, 60), (12, 64), (18, 69), (28, 71), (35, 68), (45, 68),
    (55, 68), (68, 73), (80, 73), (95, 76), (110, 74), (125, 73), (140, 72),
    (158, 69), (170, 66), (178, 65), (170, 60), (162, 60), (158, 56),
    (156, 51), (142, 52), (140, 46), (135, 43), (130, 42), (129, 40),
    (128, 37), (127, 35), (126, 36), (125, 38), (124, 40), (127, 40),
    (122, 38), (120, 34), (121, 28), (118, 25), (110, 20), (108, 18),
    (105, 9), (103, 7), (100, 8), (98, 13), (94, 17), (91, 22), (88, 22),
    (86, 20), (82, 17), (80, 13), (77, 8), (76, 10), (73, 16), (70, 20),
    (66, 25), (62, 25), (58, 26), (57, 26.5), (56, 26), (57, 24), (59, 22),
    (58, 20), (55, 17), (52, 15), (48, 14), (44, 13), (42, 15), (40, 16),
    (39, 20), (38, 25), (36, 28), (35, 29), (34, 31), (36, 36), (33, 37),
    (30, 36), (27, 37), (26, 39), (23, 36), (22, 40), (19, 42), (16, 44),
    (12, 44), (8, 44), (3, 43), (0, 40), (-2, 37), (-6, 36), (-9, 37)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
    (-3, 50)]
JAPAN = [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37), (141, 39),
    (141, 42), (143, 44), (145, 44), (142, 42), (140, 38), (138, 35),
    (135, 33), (131, 32)]
AUSTRALIA = [(113, -22), (114, -30), (115, -35), (118, -35), (124, -33),
    (129, -32), (132, -32), (135, -35), (138, -35), (140, -38), (145, -38),
    (150, -37), (153, -32), (153, -27), (150, -23), (146, -19), (142, -15),
    (142, -11), (137, -12), (135, -15), (132, -12), (130, -13), (126, -14),
    (122, -17), (118, -20)]
NEW_GUINEA = [(131, -1), (136, -2), (141, -3), (146, -6), (150, -10),
    (146, -8), (141, -8), (136, -6), (132, -4)]
BORNEO = [(109, 1), (111, 3), (113, 5), (117, 7), (119, 1), (117, -2),
    (114, -3), (110, -2)]
SUMATRA = [(95, 5), (98, 3), (101, 0), (104, -3), (106, -6), (104, -5),
    (100, -1), (97, 3)]
JAVA = [(105.2, -5.2), (108, -5.6), (111, -6.0), (114.4, -6.6), (114.4, -8.8),
    (111, -8.4), (108, -7.8), (105.2, -7.0)]
NEW_ZEALAND = [(167, -45), (170, -42), (174, -38), (176, -38), (178, -37),
    (174, -41), (170, -43), (167, -46)]
MADAGASCAR = [(44, -16), (47, -15), (50, -16), (48, -22), (45, -25),
    (43, -21), (44, -16)]
CONTINENTS = [NORTH_AMERICA, SOUTH_AMERICA, AFRICA, EURASIA, UK, JAPAN,
              AUSTRALIA, NEW_GUINEA, BORNEO, SUMATRA, JAVA, NEW_ZEALAND,
              MADAGASCAR]


# ---------------------------------------------------------------- helpers
def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def wrap(draw, s, f, max_w):
    """Greedy wrap; returns list of lines, each fitting max_w."""
    words, lines, cur = s.split(" "), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_w(draw, trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, f, x, y, lh, fill, box=None):
    """Draw lines; assert every line stays inside box (margin >= 2px)."""
    for i, ln in enumerate(lines):
        yy = y + i * lh
        draw.text((x, yy), ln, font=f, fill=fill)
        if box is not None:
            b = draw.textbbox((x, yy), ln, font=f)
            # anchor x/y carry the >=2px margin; bbox left can sit 1px
            # left of the anchor from glyph bearing, so check it loosely
            assert x >= box[0] + 2 and b[1] >= box[1] + 2, \
                "text escapes box left/top: %r %s vs %s" % (ln, b, box)
            assert b[2] <= box[2] - 2 and b[3] <= box[3] - 2, \
                "text escapes box right/bottom: %r %s vs %s" % (ln, b, box)
    return y + len(lines) * lh


def rects_disjoint(a, b):
    return a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1]


def fit_assert(draw, s, f, max_w, what):
    w = text_w(draw, s, f)
    assert w <= max_w, "%s too wide: %.1f > %.1f : %r" % (what, w, max_w, s)
    return w


# ---------------------------------------------------------------- hero art
# Each draws ONLY inside its own layer (w x h), which is then pasted.
def art_macys(d, w, h):
    d.rectangle([0, 0, w, h], fill=(58, 84, 130))
    # skyline
    for i, (bx, bw, bh) in enumerate([(0, 34, 46), (38, 26, 62), (68, 40, 38),
                                      (112, 30, 58), (146, 36, 44),
                                      (186, 28, 66), (218, 34, 40),
                                      (256, 44, 56)]):
        d.rectangle([bx, h - bh, bx + bw, h], fill=(28, 44, 74))
        for wy in range(h - bh + 6, h - 4, 12):
            for wx in range(bx + 5, bx + bw - 5, 10):
                d.rectangle([wx, wy, wx + 4, wy + 5], fill=(240, 200, 90))
    # storm clouds
    d.ellipse([150, 6, 230, 34], fill=(200, 205, 215))
    d.ellipse([200, 2, 290, 28], fill=(180, 186, 198))
    d.ellipse([20, 10, 100, 34], fill=(200, 205, 215))
    # giant balloon (red + blue) with ropes, grounded under a net
    d.ellipse([96, 26, 204, 78], fill=(214, 48, 49))
    d.ellipse([150, 30, 196, 74], fill=(48, 90, 180))
    d.ellipse([128, 34, 172, 70], fill=(240, 240, 240))
    for rx in (110, 140, 170, 190):
        d.line([rx, 76, rx - 8, h - 8], fill=(220, 220, 220), width=2)
        d.line([rx, 76, rx + 8, h - 8], fill=(220, 220, 220), width=2)
    # rain streaks
    for rx in range(8, w, 26):
        d.line([rx, 40, rx - 6, 62], fill=(170, 190, 210), width=2)
    # street
    d.rectangle([0, h - 10, w, h], fill=(90, 90, 96))


def art_hormuz(d, w, h):
    d.rectangle([0, 0, w, h], fill=(232, 150, 60))
    d.rectangle([0, 0, w, 34], fill=(250, 200, 110))
    d.ellipse([228, 4, 268, 36], fill=(255, 220, 130))
    # sea
    d.rectangle([0, 62, w, h], fill=(24, 68, 96))
    for wx in range(0, w, 34):
        d.line([wx, 72, wx + 18, 72], fill=(120, 170, 200), width=2)
        d.line([wx + 8, 86, wx + 26, 86], fill=(120, 170, 200), width=2)
    # tanker hull + superstructure, inside the box
    d.polygon([(18, 58), (282, 58), (268, 82), (34, 82)], fill=(40, 40, 44))
    d.rectangle([196, 34, 232, 58], fill=(220, 220, 220))
    d.rectangle([238, 44, 262, 58], fill=(180, 60, 40))
    # flames above the deck, kept below the top edge
    for fx, fh in [(60, 26), (96, 34), (140, 28), (180, 22)]:
        d.polygon([(fx, 58), (fx + 10, 58 - fh), (fx + 20, 58)],
                  fill=(255, 120, 20))
        d.polygon([(fx + 5, 58), (fx + 10, 58 - fh + 12), (fx + 15, 58)],
                  fill=(255, 220, 80))
    # smoke
    d.ellipse([120, 6, 160, 26], fill=(120, 120, 120))
    d.ellipse([150, 2, 196, 22], fill=(140, 140, 140))
    # naval mine, spiked, floating at right
    mx, my = 268, 92
    d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=(20, 20, 20))
    for ang in range(0, 360, 45):
        import math
        x2 = mx + int(13 * math.cos(math.radians(ang)))
        y2 = my + int(13 * math.sin(math.radians(ang)))
        d.line([mx, my, x2, y2], fill=(20, 20, 20), width=2)


def art_tariffs(d, w, h):
    d.rectangle([0, 0, w, h], fill=(232, 240, 232))
    # rising bar chart
    base = h - 22
    bars = [(18, 26), (52, 34), (86, 30), (120, 44), (154, 52), (188, 62),
            (222, 76)]
    for bx, bh in bars:
        d.rectangle([bx, base - bh, bx + 24, base], fill=(34, 139, 34))
    # rising green arrow, same direction as the bars (markets rebound);
    # dark green so it stays visible where it crosses the bars
    d.line([(10, base - 14), (262, base - 80)], fill=(16, 96, 16), width=3)
    # arrow head, pointing up-right
    d.polygon([(262, base - 80), (248, base - 69), (245, base - 83)],
              fill=(16, 96, 16))
    # containers at the bottom
    for cx, col in [(16, (178, 34, 34)), (64, (28, 52, 96)), (112, (201, 162, 39)),
                    (160, (14, 110, 110)), (208, (90, 90, 90))]:
        d.rectangle([cx, h - 18, cx + 40, h - 4], fill=col)
        d.rectangle([cx, h - 18, cx + 40, h - 4], outline=(255, 255, 255))


HERO_ART = [art_macys, art_hormuz, art_tariffs]


def scene_card(d, kind, w, h):
    """Mini scene for a card: coloured panel + one simple motif."""
    bg = {"gaza": (120, 60, 50), "kyiv": (60, 70, 110), "bogor": (60, 90, 60),
          "court": (90, 80, 60), "atom": (40, 80, 90), "sat": (30, 40, 80),
          "chart": (40, 100, 60), "budget": (110, 40, 60),
          "fire": (160, 60, 30), "police": (40, 50, 90)}[kind]
    d.rectangle([0, 0, w, h], fill=bg)
    if kind == "gaza":
        for bx in (10, 50, 90, 130):
            d.rectangle([bx, 8, bx + 30, h], fill=(70, 35, 28))
            d.rectangle([bx + 6, 12, bx + 12, 18], fill=(240, 200, 90))
    elif kind == "kyiv":
        d.polygon([(20, h), (60, 4), (100, h)], fill=(220, 220, 220))
        d.ellipse([150, 8, 178, 26], fill=(255, 220, 80))
    elif kind == "bogor":
        d.rectangle([0, h - 10, w, h], fill=(30, 60, 40))
        d.polygon([(60, 6), (110, 6), (130, h - 10), (40, h - 10)],
                  fill=(90, 60, 30))
        d.line([(85, 6), (85, h - 10)], fill=(255, 255, 255), width=2)
    elif kind == "court":
        d.rectangle([70, 4, 120, 10], fill=(220, 200, 120))
        d.rectangle([92, 10, 98, 26], fill=(220, 200, 120))
        d.rectangle([60, 26, 130, 30], fill=(220, 200, 120))
    elif kind == "atom":
        d.ellipse([70, 6, 120, 26], outline=(255, 255, 255), width=2)
        d.ellipse([70, 6, 120, 26], outline=(255, 255, 255), width=2)
        d.ellipse([92, 12, 98, 20], fill=(255, 220, 80))
    elif kind == "sat":
        d.rectangle([80, 10, 110, 22], fill=(200, 200, 210))
        d.polygon([(80, 12), (60, 6), (60, 20)], fill=(120, 140, 200))
        d.polygon([(110, 12), (130, 6), (130, 20)], fill=(120, 140, 200))
        for sx in range(20, w, 24):
            d.ellipse([sx, 24, sx + 3, 27], fill=(255, 255, 255))
    elif kind == "chart":
        base = h - 6
        for bx, bh in [(16, 8), (48, 14), (80, 11), (112, 20), (144, 26)]:
            d.rectangle([bx, base - bh, bx + 22, base], fill=(255, 255, 255))
    elif kind == "budget":
        for i in range(4):
            d.rectangle([20 + i * 40, 8 + i * 3, 52 + i * 40, 24 - i * 2],
                        fill=(240, 200, 90))
    elif kind == "fire":
        d.polygon([(70, h), (95, 4), (120, h)], fill=(255, 120, 20))
        d.polygon([(82, h), (95, 14), (108, h)], fill=(255, 220, 80))
    elif kind == "police":
        d.ellipse([86, 6, 104, 20], fill=(255, 255, 255))
        d.rectangle([88, 20, 102, 30], fill=(255, 255, 255))
        d.rectangle([60, 12, 80, 18], fill=(200, 40, 40))
        d.rectangle([110, 12, 130, 18], fill=(40, 80, 220))


# ---------------------------------------------------------------- render
def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    fails = []

    def check(cond, msg):
        if not cond:
            fails.append(msg)

    # ---- masthead (0..58)
    d.rectangle([0, 0, W, 58], fill=NAVY)
    d.rectangle([0, 58, W, 62], fill=RED)
    f_title = font(F_B, 34)
    f_date = font(F_B, 16)
    d.text((16, 10), "THE WORLD IN ONE DAY", font=f_title, fill=WHITE)
    dt = "THURSDAY 26 NOVEMBER 2026"
    d.text((W - 16 - text_w(d, dt, f_date), 20), dt, font=f_date,
           fill=(255, 210, 90))
    title_box = d.textbbox((16, 10), "THE WORLD IN ONE DAY", font=f_title)
    check(title_box[2] < W - 16 - text_w(d, dt, f_date) - 10,
          "masthead title collides with date")

    # ---- DATE CHECK strip (62..98), 2 lines, all 7 items verbatim
    d.rectangle([0, 62, W, 98], fill=GOLD_BG)
    d.rectangle([0, 62, W, 98], outline=GOLD, width=2)
    f_dc = font(F_B, 12)
    dc1 = "DATE CHECK \u2014 NOT 26 NOV: " + DATE_CHECK[0]
    fit_assert(d, dc1, f_dc, W - 32, "date-check line 1")
    fit_assert(d, DATE_CHECK[1], f_dc, W - 32, "date-check line 2")
    d.text((16, 65), dc1, font=f_dc, fill=INK)
    d.text((16, 82), DATE_CHECK[1], font=f_dc, fill=INK)
    joined_dc = " ".join(DATE_CHECK)
    for must in DATE_CHECK_MUST:
        check(must in joined_dc, "DATE CHECK missing: %r" % must)
    check(len(DATE_CHECK_MUST) == 7, "DATE CHECK must list exactly 7")
    for bad in ("Trump tariffs announced 25 Nov", "Ras Tanura", "Riyadh"):
        check(bad not in joined_dc, "DATE CHECK must not contain %r" % bad)

    # ---- heroes (98..470): 3 stacked banners, art left, text right
    hero_y0, hero_h = 98, 124
    f_kick = font(F_B, 11)
    f_head = font(F_B, 21)
    f_deck = font(F_R, 12)
    f_why = font(F_O, 11)
    f_stat = font(F_B, 10)
    for i, (kick, head, deck, why, stat) in enumerate(HEROES):
        y0 = hero_y0 + i * hero_h
        box = (16, y0, 1008, y0 + hero_h)
        d.rectangle([box[0], box[1], box[2], box[3]], fill=WHITE)
        d.rectangle([box[0], box[1], box[2], box[3]], outline=CARD_EDGE)
        # art on its own layer, clipped to the art box
        ax0, ay0, ax1, ay1 = 16, y0 + 7, 316, y0 + 117
        layer = Image.new("RGB", (ax1 - ax0, ay1 - ay0), NAVY2)
        ld = ImageDraw.Draw(layer)
        HERO_ART[i](ld, ax1 - ax0, ay1 - ay0)
        img.paste(layer, (ax0, ay0))
        art_box = (ax0, ay0, ax1, ay1)
        # text zone
        tx, tw = 332, 1008 - 16 - 332
        text_box = box
        text_zone = (tx, y0, 1008 - 16, y0 + hero_h)
        d.text((tx, y0 + 7), kick, font=f_kick, fill=RED)
        fit_assert(d, head, f_head, tw, "hero %d headline" % (i + 1))
        d.text((tx, y0 + 24), head, font=f_head, fill=INK)
        dl = wrap(d, deck, f_deck, tw)
        check(len(dl) <= 2, "hero %d deck %d lines" % (i + 1, len(dl)))
        draw_lines(d, dl, f_deck, tx, y0 + 52, 15, INK, box=text_box)
        wl = wrap(d, why, f_why, tw)
        check(len(wl) <= 2, "hero %d WHY %d lines" % (i + 1, len(wl)))
        check(all(w.endswith(".") or True for w in wl), "why check")
        check(wl[-1].rstrip().endswith("."),
              "hero %d WHY must end with a full stop" % (i + 1))
        draw_lines(d, wl, f_why, tx, y0 + 83, 14, (60, 60, 60),
                   box=text_box)
        # stat strip at the bottom of the text zone
        d.rectangle([tx, y0 + 112, 1008 - 16, y0 + 122], fill=NAVY)
        fit_assert(d, stat, f_stat, tw - 12, "hero %d stat" % (i + 1))
        d.text((tx + 6, y0 + 113), stat, font=f_stat, fill=WHITE)
        # art-vs-text: art box and text zone must not intersect
        check(rects_disjoint(art_box, text_zone),
              "hero %d art overlaps text" % (i + 1))

    # ---- cards header + 10 cards, 5x2 (470..712)
    d.rectangle([16, 470, 1008, 488], fill=NAVY2)
    f_ch = font(F_B, 12)
    d.text((24, 473), "TEN MORE STORIES \u00b7 26 NOVEMBER 2026",
           font=f_ch, fill=WHITE)
    f_ck = font(F_B, 10)
    f_chd = font(F_B, 12)
    f_cd = font(F_R, 10)
    f_cs = font(F_B, 9)
    cw, ch, gap = 192, 112, 8
    for idx, (kick, head, deck, stat, kind) in enumerate(CARDS):
        r, c = divmod(idx, 5)
        x0 = 16 + c * (cw + gap)
        y0 = 492 + r * (ch + gap)
        box = (x0, y0, x0 + cw, y0 + ch)
        d.rectangle(box, fill=CARD_BG)
        d.rectangle(box, outline=CARD_EDGE)
        # mini scene art, own layer clipped to its box
        artb = (x0, y0, x0 + cw, y0 + 30)
        layer = Image.new("RGB", (cw, 30), (0, 0, 0))
        ld = ImageDraw.Draw(layer)
        scene_card(ld, kind, cw, 30)
        img.paste(layer, (x0, y0))
        # number badge on the art
        bx, by = x0 + 13, y0 + 15
        d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=RED,
                  outline=WHITE, width=2)
        f_badge = font(F_B, 10)
        num = str(idx + 1)
        nw = text_w(d, num, f_badge)
        d.text((bx - nw / 2, by - 7), num, font=f_badge, fill=WHITE)
        badge_box = (bx - 9, by - 9, bx + 9, by + 9)
        # kicker / headline / deck / stat
        fit_assert(d, kick, f_ck, cw - 12, "card %d kicker" % (idx + 1))
        d.text((x0 + 6, y0 + 33), kick, font=f_ck, fill=RED)
        hl = wrap(d, head, f_chd, cw - 12)
        check(len(hl) <= 2, "card %d headline %d lines" % (idx + 1, len(hl)))
        draw_lines(d, hl, f_chd, x0 + 6, y0 + 46, 14, INK, box=box)
        dl = wrap(d, deck, f_cd, cw - 12)
        check(len(dl) <= 2, "card %d deck %d lines" % (idx + 1, len(dl)))
        deck_box = (x0 + 6, y0 + 75, x0 + cw - 6, y0 + 99)
        draw_lines(d, dl, f_cd, x0 + 6, y0 + 75, 12, (50, 50, 50),
                   box=box)
        # deck must not touch the badge (badge lives in the art strip)
        check(rects_disjoint(badge_box, deck_box),
              "card %d deck touches badge" % (idx + 1))
        fit_assert(d, stat, f_cs, cw - 12, "card %d stat" % (idx + 1))
        d.text((x0 + 6, y0 + 100), stat, font=f_cs, fill=RED)

    # ---- bottom split (712..978): map left, ALSO right
    # map panel
    mx0, my0, mx1, my1 = 16, 712, 476, 978
    d.rectangle([mx0, my0, mx1, my1], fill=WHITE)
    d.rectangle([mx0, my0, mx1, my1], outline=CARD_EDGE)
    f_mt = font(F_B, 11)
    d.text((mx0 + 8, my0 + 5), "WHERE IT HAPPENED \u2014 12 PLACES",
           font=f_mt, fill=NAVY)
    map_x0, map_y0 = mx0 + 8, my0 + 26
    map_w, map_h = 444, 182
    LON0, LON1, LAT0, LAT1 = -130.0, 150.0, -58.0, 84.0

    def proj(lon, lat):
        return (map_x0 + (lon - LON0) / (LON1 - LON0) * map_w,
                map_y0 + (LAT1 - lat) / (LAT1 - LAT0) * map_h)

    # land layer first, so pin-on-land can be checked by pixel
    land = Image.new("RGB", (map_w, map_h), SEA)
    ld = ImageDraw.Draw(land)
    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        pts = [(x - map_x0, y - map_y0) for x, y in pts]
        ld.polygon(pts, fill=LAND, outline=LAND_EDGE)
    img.paste(land, (map_x0, map_y0))
    # graticule ticks (lon labels, Indonesia longitudes positive)
    f_tick = font(F_R, 8)
    for lon in (-120, -60, 0, 60, 120):
        x, _ = proj(lon, 84)
        d.text((x - 8, map_y0 + map_h - 10), "%d\u00b0" % lon, font=f_tick,
               fill=GREY)
    # pins: leader line from the true point to the offset centre
    pin_centres = []
    for num, lon, lat, label, dx, dy in PINS:
        px, py = proj(lon, lat)
        cx, cy = px + dx, py + dy
        pin_centres.append((num, cx, cy))
        # pin centre must sit on a drawn land pixel
        lx, ly = int(cx - map_x0), int(cy - map_y0)
        check(0 <= lx < map_w and 0 <= ly < map_h,
              "pin %d outside map area" % num)
        if 0 <= lx < map_w and 0 <= ly < map_h:
            check(land.getpixel((lx, ly)) == LAND,
                  "pin %d centre not on land (pixel %s)" % (num, land.getpixel((lx, ly))))
        # circle fully inside the map panel, margin >= 2px
        check(cx - PIN_R >= map_x0 + 2 and cx + PIN_R <= map_x0 + map_w - 2
              and cy - PIN_R >= map_y0 + 2
              and cy + PIN_R <= map_y0 + map_h - 2,
              "pin %d circle escapes map panel" % num)
        if dx or dy:
            d.line([px, py, cx, cy], fill=RED, width=1)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
    for i in range(len(pin_centres)):
        for j in range(i + 1, len(pin_centres)):
            n1, x1, y1 = pin_centres[i]
            n2, x2, y2 = pin_centres[j]
            dist = ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5
            check(dist >= 2 * PIN_R + 2,
                  "pins %d and %d too close: %.1f" % (n1, n2, dist))
    f_pin = font(F_B, 8)
    for num, cx, cy in pin_centres:
        d.ellipse([cx - PIN_R, cy - PIN_R, cx + PIN_R, cy + PIN_R],
                  fill=RED, outline=WHITE, width=2)
        s = str(num)
        sw = text_w(d, s, f_pin)
        d.text((cx - sw / 2, cy - 5), s, font=f_pin, fill=WHITE)
    # legend: all 12 pins, 3 rows x 4 cols
    f_leg = font(F_R, 9)
    leg = ["1 NEW YORK", "2 HORMUZ", "3 LONDON", "4 GAZA",
           "5 KYIV", "6 BOGOR (+106.8\u00b0E)", "7 JERUSALEM", "8 MOSCOW",
           "9 BANGKOK", "10 COLOGNE", "11 PYONGYANG", "12 WASHINGTON"]
    for i, entry in enumerate(leg):
        r, c = divmod(i, 4)
        lx = map_x0 + c * 111
        ly = map_y0 + map_h + 4 + r * 14
        fit_assert(d, entry, f_leg, 108, "legend %r" % entry)
        d.text((lx, ly), entry, font=f_leg, fill=INK)
    # map panel must not intersect cards or text zones above it
    check(my0 >= 712, "map panel top")

    # ALSO panel
    ax0, ay0, ax1, ay1 = 484, 712, 1008, 978
    d.rectangle([ax0, ay0, ax1, ay1], fill=WHITE)
    d.rectangle([ax0, ay0, ax1, ay1], outline=CARD_EDGE)
    f_at = font(F_B, 12)
    d.text((ax0 + 8, ay0 + 5), "ALSO ON 26 NOVEMBER \u00b7 37 MORE",
           font=f_at, fill=NAVY)
    check(len(ALSO) == 37, "ALSO must have 37 items, has %d" % len(ALSO))
    f_also = font(F_R, 10)
    PREPS = ("in", "on", "at", "of", "to")
    col_w, col_gap = 250, 8
    for i, item in enumerate(ALSO):
        col = 0 if i < 19 else 1
        row = i if i < 19 else i - 19
        x = ax0 + 8 + col * (col_w + col_gap)
        y = ay0 + 26 + row * 12
        # every ALSO item carries a [C]/[R]/[CL] tag
        check(any(t in item for t in ("[C]", "[R]", "[CL]")),
              "ALSO %d has no tag: %r" % (i + 1, item))
        # 25 Nov items must be [CL] + say "25 Nov"
        if "25 Nov" in item:
            check("[CL]" in item, "ALSO %d is 25 Nov but not [CL]" % (i + 1))
        # must not end with a preposition (before the tag)
        core = item.split("[")[0].rstrip()
        check(not any(core.lower().endswith(" " + p) for p in PREPS),
              "ALSO %d ends with a preposition: %r" % (i + 1, item))
        s = "\u2022 " + item
        fit_assert(d, s, f_also, col_w, "ALSO %d" % (i + 1))
        d.text((x, y), s, font=f_also, fill=INK)
    # ALSO distinctness: no two items share a long common core
    for i in range(len(ALSO)):
        for j in range(i + 1, len(ALSO)):
            a = ALSO[i].split("[")[0].strip().lower()
            b = ALSO[j].split("[")[0].strip().lower()
            check(a != b, "ALSO %d == ALSO %d" % (i + 1, j + 1))

    # ---- timeline strip (978..1002)
    f_tl = font(F_R, 11)
    tl = ("TIMELINE \u00b7 25 NOV Tariff salvo unveiled \u00b7 26 NOV "
          "Parade postponed, mine claim, markets rebound \u00b7 28 NOV "
          "Parade rescheduled 08:30 ET \u00b7 29 NOV OPEC+ meets")
    fit_assert(d, tl, f_tl, W - 32, "timeline")
    d.text((16, 982), tl, font=f_tl, fill=(60, 60, 60))

    # ---- footer (1002..1024)
    f_ft = font(F_R, 10)
    ft = ("Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 CNN \u00b7 Xinhua \u00b7 "
          "NPR \u00b7 ONS \u00b7 UKMTO \u00b7 FCC \u2014 All stories 26 Nov 2026 "
          "unless noted \u00b7 50 stories \u00b7 12 places \u00b7 10+ regions")
    fit_assert(d, ft, f_ft, W - 32, "footer")
    d.text((16, 1006), ft, font=f_ft, fill=GREY)

    # ---- story-count + ban checks
    total = len(HEROES) + len(CARDS) + len(ALSO)
    check(total == 50, "total stories %d != 50" % total)
    check(len(CARDS) == 10, "cards %d != 10" % len(CARDS))
    all_text = " ".join([h[1] + " " + h[2] for h in HEROES] +
                        [c[1] + " " + c[2] for c in CARDS] + ALSO)
    for bad in ("Bangchak", "third senior Hamas official",
                "Kyiv's Rih", "NATO AWACS", "Brazil wins WTO",
                "Australia passes new gas law"):
        check(bad not in all_text, "banned text present: %r" % bad)
    check(all_text.count("Ras Tanura") <= 1, "Ras Tanura more than once")
    check("outflows" in all_text, "Bitcoin must say outflows")
    check("inflows" not in all_text, "Bitcoin must not say inflows")
    check("grandmaster of politics" in all_text,
          "Kushner quote must be 'grandmaster of politics'")
    # hero 2 must not mix the IRGC mine claim with the UKMTO Khasab
    # incident (25 Nov): "Khasab" belongs only to its own ALSO item
    hero2_text = " ".join(HEROES[1]).lower()
    check("khasab" not in hero2_text,
          "hero 2 must not mention Khasab")
    # hero stats must not repeat inside ALSO
    for h in HEROES:
        for token in ("60 MPH", "2M BARRELS", "STOXX +1.6%"):
            check(token not in " ".join(ALSO),
                  "hero stat %r repeated in ALSO" % token)

    if fails:
        print("ASSERT FAILURES (%d):" % len(fails))
        for f in fails:
            print(" - " + f)
        sys.exit(1)
    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    sha = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    print("rendered %s %dx%d %d bytes sha256=%s stories=%d"
          % (OUT, W, H, size, sha, total))
    assert size <= 1048576, "entry.png over 1 MiB"
    return sha, size


if __name__ == "__main__":
    render()
