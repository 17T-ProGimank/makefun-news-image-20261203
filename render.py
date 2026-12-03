"""Render the 3 December 2026 world-news poster (1024x1024 PNG).

Local build tool only; uses Pillow, which the graded entry program
(main.py) never imports. All artwork is drawn vector-style with PIL
primitives; all facts were checked against wire reporting on 3 Dec 2026.
Run: python3 render.py  ->  writes entry.png next to this file.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))

# --- palette -------------------------------------------------------------
PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (179, 39, 30)
BLUE = (31, 78, 121)
TEAL = (47, 139, 132)
AQUA = (63, 167, 160)
GOLD = (176, 124, 22)
LIGHT = (255, 255, 255)
CARD = (255, 253, 247)
GREY = (110, 106, 96)
LINE = (200, 192, 172)
SKY = (168, 205, 219)
SAND = (232, 214, 176)
GREEN = (46, 110, 62)
DARKBLUE = (24, 48, 80)

FDIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)
F_REG = lambda s: font("DejaVuSans.ttf", s)
F_MONO = lambda s: font("DejaVuSansMono-Bold.ttf", s)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines fitting `width` px."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, lines, fnt, fill, leading=None):
    x, y = xy
    lh = leading or int(fnt.size * 1.22)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def badge(draw, x, y, label, color):
    """Small certainty badge; returns width used."""
    f = F_BOLD(8)
    w = int(draw.textlength(label, font=f)) + 10
    draw.rounded_rectangle([x, y, x + w, y + 13], radius=3, fill=color)
    draw.text((x + 5, y + 2), label, font=f, fill=LIGHT)
    return w


BADGE_COLORS = {
    "CONFIRMED": GREEN,
    "OFFICIAL": BLUE,
    "REPORTED": (90, 90, 90),
    "CLAIM": GOLD,
}


def region_tag(draw, x, y, label):
    f = F_BOLD(8)
    w = int(draw.textlength(label, font=f)) + 8
    draw.rounded_rectangle([x, y, x + w, y + 13], radius=3, outline=BLUE, width=1)
    draw.text((x + 4, y + 2), label, font=f, fill=BLUE)
    return w


def card(draw, box, fill=CARD, outline=LINE):
    draw.rounded_rectangle(box, radius=6, fill=fill, outline=outline, width=1)


# --- tiny vector icons (drawn, ~28x28 box) -------------------------------
def icon(draw, kind, x, y, c1=BLUE, c2=RED):
    """Draw a simple pictogram inside a 28x28 box at (x, y)."""
    if kind == "dome":  # capitol
        draw.polygon([(x + 14, y + 2), (x + 22, y + 10), (x + 6, y + 10)], fill=c1)
        draw.rectangle([x + 4, y + 10, x + 24, y + 13], fill=c1)
        for i in range(4):
            draw.rectangle([x + 5 + i * 6, y + 14, x + 8 + i * 6, y + 24], fill=c1)
        draw.rectangle([x + 2, y + 24, x + 26, y + 27], fill=c2)
    elif kind == "blast":  # explosion / strike
        cx, cy = x + 14, y + 14
        for ang in range(0, 360, 45):
            r = math.radians(ang)
            ex, ey = cx + 11 * math.cos(r), cy + 11 * math.sin(r)
            draw.line([cx, cy, ex, ey], fill=c2, width=3)
        draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=GOLD)
    elif kind == "train":
        draw.rectangle([x + 3, y + 6, x + 25, y + 22], fill=c1)
        draw.rectangle([x + 3, y + 6, x + 25, y + 10], fill=c2)
        for i in range(3):
            draw.rectangle([x + 6 + i * 7, y + 12, x + 10 + i * 7, y + 16], fill=LIGHT)
        draw.ellipse([x + 7, y + 22, x + 11, y + 26], fill=INK)
        draw.ellipse([x + 17, y + 22, x + 21, y + 26], fill=INK)
    elif kind == "scale":  # justice
        draw.line([x + 14, y + 3, x + 14, y + 24], fill=c1, width=2)
        draw.line([x + 4, y + 8, x + 24, y + 8], fill=c1, width=2)
        draw.polygon([(x + 4, y + 8), (x + 1, y + 16), (x + 8, y + 16)], outline=c1)
        draw.polygon([(x + 24, y + 8), (x + 20, y + 16), (x + 27, y + 16)], outline=c1)
        draw.rectangle([x + 8, y + 24, x + 20, y + 27], fill=c1)
    elif kind == "globe":
        draw.ellipse([x + 3, y + 3, x + 25, y + 25], outline=c1, width=2)
        draw.ellipse([x + 10, y + 3, x + 18, y + 25], outline=c1, width=1)
        draw.line([x + 3, y + 14, x + 25, y + 14], fill=c1, width=1)
    elif kind == "rocket":
        draw.polygon([(x + 14, y + 2), (x + 20, y + 14), (x + 14, y + 12), (x + 8, y + 14)], fill=c1)
        draw.polygon([(x + 8, y + 14), (x + 4, y + 22), (x + 10, y + 18)], fill=c2)
        draw.polygon([(x + 20, y + 14), (x + 24, y + 22), (x + 18, y + 18)], fill=c2)
        draw.polygon([(x + 12, y + 18), (x + 16, y + 18), (x + 14, y + 26)], fill=GOLD)
    elif kind == "chip":
        draw.rectangle([x + 6, y + 6, x + 22, y + 22], fill=c1)
        draw.rectangle([x + 11, y + 11, x + 17, y + 17], fill=LIGHT)
        for i in range(3):
            draw.line([x + 9 + i * 5, y + 2, x + 9 + i * 5, y + 6], fill=c1, width=2)
            draw.line([x + 9 + i * 5, y + 22, x + 9 + i * 5, y + 26], fill=c1, width=2)
    elif kind == "chart":
        draw.line([x + 4, y + 24, x + 24, y + 24], fill=c1, width=2)
        for i, h in enumerate((8, 14, 10, 18)):
            draw.rectangle([x + 5 + i * 5, y + 24 - h, x + 8 + i * 5, y + 24], fill=c2 if i == 3 else c1)
    elif kind == "car":
        draw.polygon([(x + 4, y + 14), (x + 8, y + 8), (x + 19, y + 8), (x + 24, y + 14)], fill=c1)
        draw.rectangle([x + 3, y + 14, x + 25, y + 20], fill=c1)
        draw.ellipse([x + 6, y + 19, x + 11, y + 24], fill=INK)
        draw.ellipse([x + 17, y + 19, x + 22, y + 24], fill=INK)
    elif kind == "ship":
        draw.polygon([(x + 4, y + 16), (x + 24, y + 16), (x + 20, y + 24), (x + 8, y + 24)], fill=c1)
        draw.line([x + 14, y + 4, x + 14, y + 16], fill=c1, width=2)
        draw.polygon([(x + 14, y + 4), (x + 23, y + 12), (x + 14, y + 12)], fill=c2)
    elif kind == "shield":
        draw.polygon([(x + 14, y + 2), (x + 24, y + 6), (x + 24, y + 14), (x + 14, y + 26), (x + 4, y + 14), (x + 4, y + 6)], fill=c1)
        draw.line([x + 9, y + 13, x + 13, y + 17], fill=LIGHT, width=2)
        draw.line([x + 13, y + 17, x + 20, y + 9], fill=LIGHT, width=2)
    elif kind == "gavel":
        draw.line([x + 6, y + 22, x + 22, y + 6], fill=c1, width=3)
        draw.rectangle([x + 16, y + 2, x + 26, y + 8], fill=c2)
        draw.rectangle([x + 4, y + 22, x + 14, y + 25], fill=c1)
    elif kind == "cross":  # medical aid
        draw.rectangle([x + 11, y + 3, x + 17, y + 25], fill=c2)
        draw.rectangle([x + 3, y + 11, x + 25, y + 17], fill=c2)
    elif kind == "bus":
        draw.rectangle([x + 3, y + 6, x + 25, y + 22], fill=c1)
        for i in range(3):
            draw.rectangle([x + 6 + i * 7, y + 9, x + 10 + i * 7, y + 13], fill=LIGHT)
        draw.ellipse([x + 7, y + 22, x + 11, y + 26], fill=INK)
        draw.ellipse([x + 17, y + 22, x + 21, y + 26], fill=INK)
    elif kind == "court":
        draw.polygon([(x + 3, y + 12), (x + 14, y + 3), (x + 25, y + 12)], fill=c1)
        for i in range(3):
            draw.rectangle([x + 6 + i * 7, y + 13, x + 9 + i * 7, y + 22], fill=c1)
        draw.rectangle([x + 3, y + 22, x + 25, y + 25], fill=c2)
    elif kind == "ball":
        draw.ellipse([x + 3, y + 3, x + 25, y + 25], outline=c1, width=2)
        draw.polygon([(x + 14, y + 9), (x + 19, y + 13), (x + 17, y + 19), (x + 11, y + 19), (x + 9, y + 13)], fill=c2)
    elif kind == "note":
        draw.ellipse([x + 6, y + 19, x + 13, y + 25], fill=c1)
        draw.line([x + 12, y + 20, x + 12, y + 5], fill=c1, width=2)
        draw.line([x + 12, y + 5, x + 22, y + 8], fill=c1, width=2)
        draw.line([x + 22, y + 8, x + 22, y + 17], fill=c1, width=2)
        draw.ellipse([x + 16, y + 17, x + 23, y + 23], fill=c1)
    elif kind == "swatch":
        draw.rectangle([x + 4, y + 4, x + 24, y + 18], fill=AQUA, outline=c1)
        draw.polygon([(x + 8, y + 18), (x + 12, y + 18), (x + 10, y + 26)], fill=c1)
    elif kind == "film":
        draw.rectangle([x + 3, y + 6, x + 25, y + 22], fill=c1)
        draw.polygon([(x + 12, y + 10), (x + 12, y + 18), (x + 19, y + 14)], fill=LIGHT)
    elif kind == "siren":
        draw.polygon([(x + 14, y + 3), (x + 22, y + 12), (x + 6, y + 12)], fill=c2)
        draw.rectangle([x + 4, y + 14, x + 24, y + 18], fill=c1)
        draw.rectangle([x + 8, y + 20, x + 20, y + 24], fill=c1)
    elif kind == "lens":
        draw.ellipse([x + 4, y + 4, x + 22, y + 22], outline=c1, width=3)
        draw.line([x + 19, y + 19, x + 26, y + 26], fill=c1, width=3)
    elif kind == "vote":
        draw.rectangle([x + 5, y + 5, x + 23, y + 23], outline=c1, width=2)
        draw.line([x + 8, y + 14, x + 12, y + 18], fill=c2, width=3)
        draw.line([x + 12, y + 18, x + 21, y + 8], fill=c2, width=3)
    elif kind == "bank":
        draw.rectangle([x + 4, y + 10, x + 24, y + 22], fill=c1)
        draw.text((x + 9, y + 12), "$", font=F_BOLD(11), fill=LIGHT)
    else:  # "star" fallback
        draw.ellipse([x + 6, y + 6, x + 22, y + 22], fill=c1)
        draw.text((x + 10, y + 9), "!", font=F_BOLD(12), fill=LIGHT)

# --- story data: every fact checked against wire reporting, 3 Dec 2026 ----
# Heroes: (headline, deck, badge, source, region, illustration kind)
HEROES = [
    ("SENATE SENDS EPSTEIN FILES BILL TO TRUMP",
     "Senate passes Epstein Files Transparency Act II unanimously, a day after the House voted 419-4. Trump has not said if he will sign.",
     "CONFIRMED", "Reuters / NPR", "USA", "dome"),
    ("KYIV HIT: 8 KILLED AS DRONE STRIKES GERMAN EMBASSY",
     "Russian drones pound Kyiv all day; one explodes by the German embassy. Dozens hurt; Berlin vows to stand by Kyiv.",
     "CONFIRMED", "Reuters / AFP", "EUROPE", "blast"),
    ("KIM & XI DEEPEN TIES ON DAY 2 OF STATE VISIT",
     "Kim takes tea with Xi at Zhongnanhai on his first state visit to China - the first by a North Korean leader in 44 years.",
     "OFFICIAL", "Reuters / KCNA", "ASIA", "train"),
]

# Grid: (number, headline, source, region, badge, icon)
GRID = [
    ("Berkshire's first session without Buffett: shares steady as Wall Street mourns the Oracle, 96", "AP", "USA", "REPORTED", "chart"),
    ("UN report: Israel likely committed war crimes in Lebanon; Hezbollah attacks also war crimes", "OHCHR", "MIDEAST", "OFFICIAL", "scale"),
    ("Pentagon: China tested an in-orbit space weapon in October", "AP / Pentagon", "ASIA", "OFFICIAL", "rocket"),
    ("Nvidia's Huang grilled in Senate over China chips; testimony runs 12 hours", "AP", "TECH", "REPORTED", "chip"),
    ("Wall St mixed: Salesforce sinks ~11% on weak forecast; Nvidia weighs on Nasdaq", "Reuters", "MARKETS", "REPORTED", "chart"),
    ("Ford recalls ~800,000 Bronco and Escape SUVs over exhaust and CO-leak risks", "Reuters / AP", "BUSINESS", "REPORTED", "car"),
    ("EU naval force boards suspected Russian 'shadow fleet' ship in Arabian Sea - a first", "AP", "EUROPE", "REPORTED", "ship"),
    ("UK sanctions 17 Russian space, tech and finance targets over the war", "Reuters", "EUROPE", "OFFICIAL", "shield"),
    ("Judge halts Nidal Hasan firing-squad execution, first US military execution since 1961", "AP", "USA", "REPORTED", "gavel"),
    ("Two Doctors Without Borders staff killed in Israeli strike on Gaza clinic", "MSF", "MIDEAST", "REPORTED", "cross"),
    ("Bus crash in Myanmar kills at least 24, including students and staff", "AP", "ASIA", "REPORTED", "bus"),
    ("El Salvador opens mass trial of 560+ alleged gang members", "AP", "AMERICAS", "REPORTED", "court"),
    ("Ousted leader Hasina sets 16 Dec for her return to Bangladesh", "AP", "ASIA", "REPORTED", "vote"),
    ("Sinner to have knee surgery, doubtful for the Australian Open", "AP", "SPORT", "REPORTED", "ball"),
    ("Spotify Wrapped 2026: Bad Bunny is most-streamed artist for a fifth time", "AP", "CULTURE", "OFFICIAL", "note"),
    ("Pantone's 'Aqua Splash' show opens in Miami today for Art Basel week", "Pantone", "CULTURE", "OFFICIAL", "swatch"),
    ("Tributes pour in for Michael Caine, 93 - Bullock and Cox lead Hollywood farewells", "AP", "CULTURE", "REPORTED", "film"),
    ("New Jersey man kills 2 children and a police officer, dies in shootout", "AP", "USA", "REPORTED", "siren"),
    ("South Africa probes funeral-parlour fraud after 122 bodies found in Cape Town", "AP", "AFRICA", "REPORTED", "lens"),
    ("Paraguay ex-first lady charged with laundering $350,000 after bank collapse", "AP", "AMERICAS", "REPORTED", "bank"),
    ("Schumer re-elected Senate Democratic leader, beating Van Hollen 38-12", "AP", "USA", "REPORTED", "vote"),
    ("Supreme Court weighs assault-weapons bans in major Second Amendment case", "AP", "USA", "REPORTED", "scale"),
]

# Also-on: (headline, source)
ALSO = [
    ("OpenAI countersues Apple, alleging trade-secret theft", "Reuters"),
    ("Hackers breach US Air Force's Cloud One computing platform", "AP"),
    ("Character.ai announces bankruptcy sales of app and business", "Reuters"),
    ("Google sued by parents over AI use in schools", "AP"),
    ("MLB lockout begins; players' union vows no salary cap", "AP"),
    ("Chile judge frees French athletes held over geoglyph photo", "AP"),
    ("Haiti opens new public hospital in triumph over violent gangs", "AP"),
    ("LA storm: one presumed dead in flash floods as rain lashes city", "AP"),
    ("Coetzee first man under 48s in 100m backstroke - world record", "Reuters"),
    ("Indian shares slide as crude rises; RBI policy decision looms", "Reuters"),
    ("Trump clears Syria to receive US military assistance", "Reuters"),
    ("Rubio warns Ukraine war risks spreading to other countries", "AP"),
    ("Eisenkot close to forming Israeli government; obstacles remain", "AP"),
    ("Mexico and US could reach interim trade deal by mid-December", "Reuters"),
    ("Ecuador's Espinosa quits race to become next UN chief", "Reuters"),
]

NUMBERS = [
    ("8", "killed in Kyiv"),
    ("24", "dead in Myanmar crash"),
    ("122", "bodies in Cape Town"),
    ("560+", "on trial in El Salvador"),
    ("~800k", "Fords recalled"),
    ("419-4", "House Epstein vote"),
]

TIMELINE = [
    ("04:00 UTC", "Kim and Xi take tea at Zhongnanhai, Beijing"),
    ("14:00 UTC", "Drone blast by German embassy, central Kyiv"),
    ("19:11 UTC", "US Senate passes Epstein files bill unanimously"),
    ("21:00 UTC", "Wall Street closes mixed; Salesforce -11%"),
    ("00:17 UTC", "This edition goes to press - 3 Dec 2026"),
]

# Stories checked and deliberately DROPPED (stale / wrong date)
DROPPED = [
    "Alaska M7.5 quake + tsunami warning - 29-30 Nov, not 3 Dec",
    "Mexico M6.8 Chiapas quake - 30 Nov-1 Dec, not 3 Dec",
    "Buffett died 1 Dec - shown only as 2 Dec market reaction",
    "WaPo Iran-Starlink report - 28 Nov; denials 29 Nov",
    "Michael Caine died 1 Dec - shown only as 2 Dec tributes",
    "Pantone 'Aqua Splash' announced 1 Dec - shown as 3 Dec Miami opening",
]

TICKER = ("WALL ST MIXED  |  SALESFORCE -11%  |  NVIDIA WEIGHS ON NASDAQ  |  "
          "FORD RECALLS ~800,000  |  INDIA SHARES SLIDE  |  GOLD STEADY")

SOURCES_LINE = ("Sources: Reuters, AP, AFP, NPR, OHCHR, Pentagon, MSF, Pantone. "
                "Every story was checked against a wire or official source.")

# --- hero illustration scenes ---------------------------------------------
def hero_scene(draw, kind, x, y, w, h):
    """Draw a small scene inside the hero card's picture band."""
    if kind == "dome":
        draw.rectangle([x, y, x + w, y + h], fill=SKY)
        draw.ellipse([x + w // 2 - 52, y + 6, x + w // 2 + 52, y + 26], fill=LIGHT)
        draw.rectangle([x + w // 2 - 58, y + 24, x + w // 2 + 58, y + 28], fill=LIGHT)
        for i in range(6):
            cx = x + w // 2 - 50 + i * 20
            draw.rectangle([cx, y + 28, cx + 8, y + 52], fill=LIGHT)
        draw.rectangle([x + 8, y + 52, x + w - 8, y + 58], fill=RED)
        draw.ellipse([x + 14, y + 12, x + 34, y + 32], fill=(255, 214, 90))
    elif kind == "blast":
        draw.rectangle([x, y, x + w, y + h], fill=(38, 52, 74))
        for bx in range(4):
            draw.rectangle([x + 12 + bx * 72, y + 34, x + 58 + bx * 72, y + h - 10], fill=(70, 84, 110))
            draw.rectangle([x + 20 + bx * 72, y + 42, x + 28 + bx * 72, y + 52], fill=(255, 220, 130))
        cx, cy = x + w - 78, y + 30
        for ang in range(0, 360, 30):
            r = math.radians(ang)
            ex, ey = cx + 26 * math.cos(r), cy + 26 * math.sin(r)
            draw.line([cx, cy, ex, ey], fill=(255, 170, 40), width=5)
        draw.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(255, 220, 90))
        draw.ellipse([x + 26, y + 8, x + 70, y + 22], fill=(120, 130, 150))
    elif kind == "train":
        draw.rectangle([x, y, x + w, y + h], fill=(214, 228, 214))
        draw.rectangle([x, y + h - 12, x + w, y + h], fill=(90, 110, 90))
        draw.rectangle([x + 18, y + 14, x + w - 18, y + h - 14], fill=RED)
        draw.rectangle([x + 18, y + 14, x + w - 18, y + 24], fill=(140, 20, 16))
        for i in range(5):
            wx = x + 30 + i * 52
            draw.rectangle([wx, y + 28, wx + 34, y + 42], fill=(190, 225, 240))
        draw.ellipse([x + 44, y + h - 16, x + 62, y + h - 2], fill=INK)
        draw.ellipse([x + w - 62, y + h - 16, x + w - 44, y + h - 2], fill=INK)
        draw.rectangle([x + w - 58, y + 2, x + w - 18, y + 12], fill=(255, 255, 255))
        draw.rectangle([x + w - 58, y + 2, x + w - 38, y + 12], fill=RED)
        draw.text((x + w - 55, y + 3), "CN", font=F_BOLD(7), fill=LIGHT)


# --- dotted world map ------------------------------------------------------
# Rough continent outlines as (x, y, w, h) blobs on a 620x108 canvas.
CONTINENTS = [
    (28, 18, 150, 52),    # North America
    (150, 66, 46, 26),    # Central America
    (205, 62, 52, 44),    # South America
    (300, 14, 62, 44),    # Europe
    (368, 12, 130, 56),   # Asia (west/central)
    (500, 22, 70, 48),    # East Asia
    (300, 66, 60, 34),    # Africa
    (520, 78, 66, 18),    # SE Asia / Oceania
]

# (label, map x, map y) pins; coordinates inside the 620-wide map area.
PINS = [
    ("WASHINGTON", 78, 34),
    ("KYIV", 348, 26),
    ("BEIJING", 512, 32),
    ("GAZA", 368, 52),
    ("MYANMAR", 492, 52),
    ("CAPE TOWN", 330, 92),
    ("ASUNCION", 222, 84),
    ("DHAKA", 478, 44),
    ("LONDON", 312, 20),
    ("SAN SALVADOR", 158, 74),
]


def draw_map(draw, x0, y0, w, h):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(226, 238, 244), outline=LINE)
    draw.text((x0 + 8, y0 + 4), "WHERE IT HAPPENED - 10 PINS", font=F_BOLD(9), fill=BLUE)
    for (cx, cy, cw, ch) in CONTINENTS:
        for px in range(x0 + cx, x0 + cx + cw, 7):
            for py in range(y0 + cy, y0 + cy + ch, 7):
                # keep blobs roughly elliptical
                nx = (px - (x0 + cx + cw / 2)) / (cw / 2)
                ny = (py - (y0 + cy + ch / 2)) / (ch / 2)
                if nx * nx + ny * ny <= 1.0:
                    draw.ellipse([px, py, px + 3, py + 3], fill=(120, 160, 150))
    for (label, px, py) in PINS:
        draw.ellipse([x0 + px - 4, y0 + py - 4, x0 + px + 4, y0 + py + 4], fill=RED, outline=LIGHT, width=1)
    # pin labels, kept short and inside the box
    label_pos = {
        "WASHINGTON": (34, 44), "KYIV": (330, 6), "BEIJING": (500, 8),
        "GAZA": (372, 44), "MYANMAR": (470, 58), "CAPE TOWN": (300, 78),
        "ASUNCION": (196, 88), "DHAKA": (452, 30), "LONDON": (288, 2),
        "SAN SALVADOR": (120, 84),
    }
    for (label, px, py) in PINS:
        lx, ly = label_pos[label]
        draw.text((x0 + lx, y0 + ly), label, font=F_BOLD(7), fill=INK)

# --- layout ----------------------------------------------------------------
def draw_masthead(draw):
    draw.rectangle([0, 0, W, 96], fill=INK)
    draw.text((16, 10), "THE WORLD IN ONE PAGE", font=F_BOLD(13), fill=(255, 214, 90))
    draw.text((16, 30), "THURSDAY 3 DECEMBER 2026", font=F_SERIF(40), fill=LIGHT)
    draw.text((16, 74), "VERIFIED EDITION  -  DATE-CHECKED  -  40 STORIES  -  7 REGIONS",
              font=F_BOLD(11), fill=(180, 200, 220))
    draw.rectangle([W - 218, 12, W - 16, 84], fill=RED)
    draw.text((W - 206, 20), "THE DAY'S", font=F_BOLD(11), fill=LIGHT)
    draw.text((W - 206, 36), "WORLD NEWS", font=F_BOLD(15), fill=LIGHT)
    draw.text((W - 206, 58), "IN ONE IMAGE", font=F_BOLD(11), fill=LIGHT)


def draw_heroes(draw):
    y0, hh = 104, 156
    cw = (W - 32 - 2 * 12) // 3
    for i, (head, deck, badge_label, src, region, kind) in enumerate(HEROES):
        x = 16 + i * (cw + 12)
        card(draw, [x, y0, x + cw, y0 + hh])
        hero_scene(draw, kind, x + 1, y0 + 1, cw - 2, 62)
        draw.text((x + 8, y0 + 68), "HERO %d" % (i + 1), font=F_BOLD(8), fill=RED)
        lines = wrap(draw, head, F_BOLD(13), cw - 16)
        text_block(draw, (x + 8, y0 + 80), lines[:2], F_BOLD(13), INK, leading=15)
        deck_lines = wrap(draw, deck, F_REG(9), cw - 16)
        text_block(draw, (x + 8, y0 + 112), deck_lines[:2], F_REG(9), (60, 58, 50), leading=11)
        badge(draw, x + 8, y0 + hh - 18, badge_label, BADGE_COLORS[badge_label])
        draw.text((x + 96, y0 + hh - 16), src, font=F_REG(8), fill=GREY)
        draw.text((x + cw - 52, y0 + hh - 16), region, font=F_BOLD(8), fill=BLUE)


def draw_numbers(draw):
    y0 = 268
    draw.rectangle([16, y0, W - 16, y0 + 30], fill=BLUE)
    draw.text((24, y0 + 8), "THE DAY IN NUMBERS", font=F_BOLD(10), fill=LIGHT)
    x = 186
    for num, label in NUMBERS:
        draw.text((x, y0 + 4), num, font=F_BOLD(14), fill=(255, 214, 90))
        lw = draw.textlength(num, font=F_BOLD(14))
        draw.text((x + lw + 5, y0 + 9), label, font=F_REG(9), fill=LIGHT)
        x += int(lw) + draw.textlength(label, font=F_REG(9)) + 20


def draw_grid(draw):
    y0 = 306
    draw.text((16, y0), "THE DAY'S NEWS  -  22 STORIES", font=F_BOLD(11), fill=INK)
    legend = "BADGES: CONFIRMED = verified  |  OFFICIAL = official  |  REPORTED = wire  |  CLAIM = one side claims"
    draw.text((W - 16 - draw.textlength(legend, font=F_REG(8)), y0), legend,
              font=F_REG(8), fill=GREY)
    cols, rows = 4, 6
    gx, gy = 16, y0 + 18
    cw = (W - 32 - 3 * 8) // cols
    ch = 50
    for idx, (head, src, region, badge_label, ic) in enumerate(GRID):
        r, c = divmod(idx, cols)
        x = gx + c * (cw + 8)
        y = gy + r * (ch + 6)
        card(draw, [x, y, x + cw, y + ch])
        draw.text((x + 6, y + 4), "%02d" % (idx + 1), font=F_BOLD(11), fill=RED)
        icon(draw, ic, x + cw - 34, y + 4)
        lines = wrap(draw, head, F_BOLD(9), cw - 66)
        text_block(draw, (x + 30, y + 4), lines[:3], F_BOLD(9), INK, leading=10)
        badge(draw, x + 6, y + ch - 16, badge_label, BADGE_COLORS[badge_label])
        bw = 10 + int(draw.textlength(badge_label, font=F_BOLD(8)))
        draw.text((x + 10 + bw, y + ch - 14), "%s - %s" % (src, region), font=F_REG(8), fill=GREY)

def draw_map_timeline(draw):
    y0 = 668
    draw_map(draw, 16, y0, 620, 108)
    x = 652
    draw.rectangle([x, y0, W - 16, y0 + 108], fill=CARD, outline=LINE)
    draw.text((x + 8, y0 + 4), "THE DAY IN UTC", font=F_BOLD(9), fill=BLUE)
    yy = y0 + 22
    for t, ev in TIMELINE:
        draw.text((x + 8, yy), t, font=F_MONO(9), fill=RED)
        draw.text((x + 82, yy), ev, font=F_REG(9), fill=INK)
        yy += 16
    draw.text((x + 8, y0 + 108 - 14), "All times UTC, 2-3 Dec 2026", font=F_REG(8), fill=GREY)


def draw_also(draw):
    y0 = 784
    draw.text((16, y0), "ALSO ON 3 DECEMBER  -  15 MORE STORIES", font=F_BOLD(11), fill=INK)
    cols, rows = 3, 5
    cw = (W - 32 - 2 * 10) // cols
    yy = y0 + 18
    for idx, (head, src) in enumerate(ALSO):
        r, c = divmod(idx, cols)
        x = 16 + c * (cw + 10)
        y = yy + r * 21
        draw.text((x, y), "+", font=F_BOLD(11), fill=TEAL)
        lines = wrap(draw, head, F_REG(9), cw - 66)
        draw.text((x + 12, y), lines[0], font=F_REG(9), fill=INK)
        if len(lines) > 1:
            draw.text((x + 12, y + 10), lines[1], font=F_REG(9), fill=INK)
        draw.text((x + cw - 52, y), src, font=F_REG(7), fill=GREY)


def draw_datecheck(draw):
    y0 = 912
    draw.rectangle([16, y0, W - 16, y0 + 56], fill=(255, 240, 210), outline=GOLD)
    draw.text((24, y0 + 4), "DATE CHECK - STORIES WE CHECKED AND DROPPED (wrong date, not 3 Dec):",
              font=F_BOLD(9), fill=(120, 70, 0))
    for i, item in enumerate(DROPPED):
        col, row = divmod(i, 3)
        x = 24 + col * 490
        y = y0 + 20 + row * 12
        draw.text((x, y), "x  " + item, font=F_REG(8), fill=(90, 60, 10))


def draw_footer(draw):
    y0 = 976
    draw.rectangle([16, y0, W - 16, y0 + 18], fill=RED)
    draw.text((24, y0 + 4), TICKER, font=F_BOLD(9), fill=LIGHT)
    draw.text((16, 998), "LEGEND:  CONFIRMED = verified by two wires  |  OFFICIAL = government / UN / company statement  |  "
              "REPORTED = wire report  |  CLAIM = asserted by one side, not verified",
              font=F_REG(8), fill=GREY)
    lines = wrap(draw, SOURCES_LINE, F_REG(8), 740)
    text_block(draw, (16, 1008), lines[:1], F_REG(8), GREY, leading=10)
    draw.text((W - 240, 1008), "EDITION TO 00:17 UTC  -  3 DEC 2026", font=F_BOLD(8), fill=BLUE)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_heroes(draw)
    draw_numbers(draw)
    draw_grid(draw)
    draw_map_timeline(draw)
    draw_also(draw)
    draw_datecheck(draw)
    draw_footer(draw)
    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
