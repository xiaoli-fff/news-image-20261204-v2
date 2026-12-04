#!/usr/bin/env python3
"""Render the news-image-20261204 v2 front page: one 1024x1024 PNG.

Friday 4 December 2026, rebuilt from scratch for v2. The v1 lead was
wrong (Kim Jong Un arriving in Beijing was 1 December news); the v2
lead is the event that genuinely happened on 4 December — Kim crossing
back into North Korea at dawn after the state visit, reported that day
by Reuters from KCNA. Forty dated stories across ten regions, a
schematic world map with ten numbered pins, a UTC timeline and a trust
legend. Deterministic: no network, no clock reads, no randomness; every
story, time and trust mark is hardcoded in the tables below.
"""

import hashlib
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "entry.png"

PAGE_W, PAGE_H = 1024, 1024
EDGE = 24

PAPER = (251, 249, 243)
INK = (22, 22, 22)
GREY = (112, 110, 102)
DIVIDER = (198, 194, 184)
CRIMSON = (176, 32, 32)
BRASS = (210, 158, 58)
DEEPBLUE = (29, 56, 92)
PALE_SKY = (212, 226, 236)
LAND_TONE = (224, 220, 208)
SEA_TONE = (236, 241, 244)
CHIP_TONE = (241, 235, 223)

# Region -> accent colour used for the pictogram and tag.
ACCENTS = {
    "Middle East": (176, 32, 32),
    "Europe": (29, 56, 92),
    "Asia": (32, 118, 88),
    "India": (198, 108, 18),
    "USA": (88, 58, 138),
    "Latin America": (18, 128, 138),
    "Africa": (158, 88, 28),
    "Oceania": (18, 108, 168),
    "Tech": (68, 68, 68),
    "Sport": (138, 28, 88),
}

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def load_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


MASTHEAD = load_font(SANS_B, 34)
SECTION = load_font(SANS_B, 12)
KICKER = load_font(SANS_B, 13)
STANDFIRST = load_font(SANS, 12)
DATEFONT = load_font(SANS_B, 12)
LEADLINE = load_font(SANS_B, 29)
DECKFONT = load_font(SANS, 13)
CHIPFONT = load_font(SANS_B, 11)
KEYFONT = load_font(SANS, 10)
SMALLB = load_font(SANS_B, 10)
CLOCKFONT = load_font(SANS_B, 11)
BODYFONT = load_font(SANS, 10)
FOOTFONT = load_font(SANS, 10)

# Each story: (region, UTC hh:mm, trust, headline)
# trust: 2 = confirmed by 2+ wires/outlets, 1 = one source, 0 = unconfirmed.
# Every item below was reported on 4 Dec 2026 by the outlet named in the
# report; no item in this table needed the 0 mark.
STORIES = [
    ("Middle East", "01:31", 1, "Oil steadies near $93, Hormuz fears ease"),
    ("Middle East", "05:00", 1, "Gaza tents flood as winter rain hits camps"),
    ("Middle East", "08:00", 1, "Lebanon mines kill boy; 1m sq m at risk"),
    ("Middle East", "09:30", 1, "Sadr crowds rally in Baghdad for PM Zaidi"),
    ("Europe", "01:00", 2, "Kyiv mall strike kills four on day three"),
    ("Europe", "06:00", 2, "Russia summons UK, French envoys"),
    ("Europe", "10:00", 2, "Germany rushes IRIS-T missiles to Ukraine"),
    ("Europe", "14:00", 1, "Six EU banks plan 500m euro defence funds"),
    ("Asia", "00:30", 2, "Kim returns home at dawn after China trip"),
    ("Asia", "03:00", 2, "Yoon jail term cut to 23 years in drone case"),
    ("Asia", "05:43", 2, "Papua riots kill at least 62, police say"),
    ("Asia", "08:28", 1, "TVS Motor to invest $50m+ in Indonesia"),
    ("India", "04:15", 2, "Modi hails 'historic day' as bills clear House"),
    ("India", "07:00", 1, "India marks Navy Day on 4 December"),
    ("India", "09:11", 1, "Lokesh attacks opposition after bill nod"),
    ("India", "11:00", 1, "SpiceJet loses UK ruling on $114m jets"),
    ("USA", "13:30", 1, "US jobs data due; dollar at 21-month high"),
    ("USA", "14:30", 1, "Bolton set for sentencing in notes case"),
    ("USA", "15:30", 2, "Senators grill Nvidia chief Huang on China"),
    ("USA", "19:05", 2, "Trump to speak at TSMC Arizona opening"),
    ("Latin America", "06:32", 2, "Gonzalez returns to Venezuela after exile"),
    ("Latin America", "10:00", 1, "Mercosur leaders meet amid Milei-Lula rift"),
    ("Latin America", "12:00", 1, "Brazil GDP shrinks 0.4%, first since 2021"),
    ("Latin America", "14:00", 1, "Lula shelves spending curbs"),
    ("Africa", "06:58", 1, "South African rand slides 1% before US jobs"),
    ("Africa", "08:00", 1, "Malawi to reprofile $6.4bn domestic debt"),
    ("Africa", "10:00", 1, "Egypt, Somalia deepen military ties in Cairo"),
    ("Africa", "12:00", 1, "UNHCR: 15.4m in Sudan need shelter"),
    ("Oceania", "00:00", 2, "Sydney swelters in first major heatwave"),
    ("Oceania", "02:00", 1, "Woolworths breach hits 14m records"),
    ("Oceania", "04:00", 2, "David Jones NZ owes $20.78m; 104 jobs lost"),
    ("Oceania", "06:00", 1, "NZME hit in third NZ media cyberattack"),
    ("Tech", "07:10", 2, "Big Tech sounds encryption alarm on AI"),
    ("Tech", "11:40", 1, "Bitcoin slides towards $50,000, two-year low"),
    ("Tech", "13:00", 1, "Nvidia shares dip 1.3% after Huang hearing"),
    ("Tech", "16:00", 1, "NZ ministry drops AI policy, tests AI on mail"),
    ("Sport", "10:50", 2, "Gukesh draws Game 8, trails Sindarov 3-5"),
    ("Sport", "12:00", 1, "IPL auction list: 282 players, no Bangladeshis"),
    ("Sport", "14:00", 1, "Thompson passes Ray Allen for third"),
    ("Sport", "17:20", 1, "Tiger Woods shoots 77 on PGA comeback"),
]

# Map pins: (longitude, latitude, place, what happened there).
PINS = [
    (126.5, 40.0, "Pyongyang", "Kim returns home at dawn"),
    (30.5, 50.5, "Kyiv", "mall strike kills four"),
    (35.6, 33.3, "Habboush", "mines kill a six-year-old"),
    (77.2, 28.6, "New Delhi", "bills clear parliament"),
    (-77.0, 38.9, "Washington", "Huang grilled; Trump at TSMC"),
    (-66.9, 10.5, "Caracas", "Gonzalez returns from exile"),
    (28.0, -26.2, "Johannesburg", "rand slides 1%"),
    (151.2, -33.9, "Sydney", "first major heatwave"),
    (140.7, -2.5, "Jayapura", "Papua riots kill 62"),
    (127.0, 37.5, "Seoul", "Yoon term cut to 23 years"),
]

# Timeline ticks: (UTC hh:mm, short label).
DAY_TICKS = [
    ("00:30", "Kim home"),
    ("01:00", "Kyiv mall hit"),
    ("05:43", "Papua toll 62"),
    ("06:32", "Gonzalez back"),
    ("10:50", "Gukesh draw"),
    ("13:30", "US jobs data"),
    ("15:30", "Huang grilled"),
    ("19:05", "Trump at TSMC"),
]

FACT_CHIPS = ["CROSSED BORDER AT DAWN",
              "FIRST VISIT SINCE 1982",
              "XI PLEDGES DEEPER TIES"]


def shorten(draw, text, fnt, width):
    """Trim text with an ellipsis until it fits the given pixel width."""
    if draw.textlength(text, font=fnt) <= width:
        return text
    while text and draw.textlength(text + "...", font=fnt) > width:
        text = text[:-1]
    return text + "..."


def mark_trust(draw, cx, cy, level, radius=5):
    """Trust mark: solid disc (2+ wires), half disc (one source), ring (claim)."""
    box = [cx - radius, cy - radius, cx + radius, cy + radius]
    if level == 2:
        draw.ellipse(box, fill=INK)
    elif level == 1:
        draw.ellipse(box, outline=INK, width=1)
        draw.pieslice(box, 90, 270, fill=INK)
    else:
        draw.ellipse(box, outline=INK, width=1)


def glyph(draw, cx, cy, variant, colour):
    """Tiny geometric pictogram, cycling through five shapes."""
    s = 5
    if variant == 0:
        draw.polygon([(cx, cy - s), (cx + 2, cy - 2), (cx + s, cy),
                      (cx + 2, cy + 2), (cx, cy + s), (cx - 2, cy + 2),
                      (cx - s, cy), (cx - 2, cy - 2)], fill=colour)
    elif variant == 1:
        draw.polygon([(cx, cy - s), (cx + s, cy + s), (cx - s, cy + s)],
                     fill=colour)
    elif variant == 2:
        draw.polygon([(cx, cy - s), (cx + s, cy), (cx, cy + s), (cx - s, cy)],
                     fill=colour)
    elif variant == 3:
        draw.rectangle([cx - s, cy - s, cx + s, cy + s], fill=colour)
    else:
        draw.ellipse([cx - s, cy - s, cx + s, cy + s], outline=colour, width=2)


def numbered_disc(draw, px, py, number, radius=11, rim=True):
    """Red disc with a white number; map discs get a paper rim."""
    if rim:
        draw.ellipse([px - radius, py - radius, px + radius, py + radius],
                     fill=CRIMSON, outline=PAPER, width=2)
    else:
        draw.ellipse([px - radius, py - radius, px + radius, py + radius],
                     fill=CRIMSON)
    label = str(number)
    lw = draw.textlength(label, font=SMALLB)
    draw.text((px - lw / 2, py - 7), label, font=SMALLB, fill=(255, 255, 255))


def section_rule(draw, x, y, text):
    draw.text((x, y), text, font=SECTION, fill=CRIMSON)
    draw.line([(x, y + 18), (PAGE_W - EDGE, y + 18)], fill=DIVIDER, width=1)


def draw_masthead(draw):
    draw.text((EDGE, 14), "THE WORLD IN ONE PAGE", font=MASTHEAD, fill=INK)
    stamp = "FRIDAY, 4 DECEMBER 2026"
    sw = draw.textlength(stamp, font=DATEFONT)
    draw.text((PAGE_W - EDGE - sw, 26), stamp, font=DATEFONT, fill=INK)
    draw.line([(EDGE, 58), (PAGE_W - EDGE, 58)], fill=INK, width=2)
    draw.text((EDGE, 64),
              "40 STORIES  ·  10 REGIONS  ·  WORLD MAP + NUMBERED PINS  ·  UTC TIMELINE  ·  TRUST LEGEND  ·  ILLUSTRATED",
              font=STANDFIRST, fill=GREY)


def draw_lead_art(draw, ax0, ay0, ax1, ay1):
    """Dawn at the border: rising sun, frontier gate, armoured train."""
    draw.rectangle([ax0, ay0, ax1, ay1], fill=PALE_SKY, outline=DIVIDER)
    draw.ellipse([ax1 - 118, ay0 + 14, ax1 - 38, ay0 + 94], fill=CRIMSON)
    for cx in range(ax0 + 24, ax1 - 24, 46):
        draw.line([(cx, ay0 + 110), (cx, ay0 + 150)], fill=BRASS, width=3)
    gx0, gx1 = ax0 + 34, ax0 + 196
    base = ay1 - 60
    draw.rectangle([gx0, base, gx1, ay1 - 16], fill=DEEPBLUE)
    for px in (gx0 + 20, gx0 + 82, gx1 - 28):
        draw.rectangle([px, base - 36, px + 8, base], fill=DEEPBLUE)
    draw.polygon([(gx0 - 14, base - 32), (gx0 + 82, base - 60),
                  (gx1 + 14, base - 32)], fill=CRIMSON)
    draw.polygon([(gx0 - 8, base - 60), (gx0 + 82, base - 80),
                  (gx1 + 8, base - 60)], fill=CRIMSON)
    for wx in range(gx0 + 14, gx1 - 10, 22):
        draw.rectangle([wx, base + 8, wx + 10, base + 22], fill=BRASS)
    ty = ay1 - 46
    draw.rectangle([ax0 + 8, ty, ax1 - 8, ty + 28], fill=INK)
    for wx in range(ax0 + 22, ax1 - 22, 30):
        draw.rectangle([wx, ty + 7, wx + 16, ty + 17], fill=BRASS)
    for cx in range(ax0 + 32, ax1 - 22, 44):
        draw.ellipse([cx - 8, ty + 28, cx + 8, ty + 40], fill=INK)


def draw_lead(draw):
    top = 92
    draw.text((EDGE, top), "LEAD STORY  ·  ASIA", font=KICKER, fill=CRIMSON)
    draw.text((EDGE, top + 20), "Kim comes home", font=LEADLINE, fill=INK)
    draw.text((EDGE, top + 52), "at dawn after China trip", font=LEADLINE, fill=INK)
    deck = ("North Korea's leader crosses back over the border\n"
            "at dawn aboard his armoured train, closing his first\n"
            "state visit to China since 1982, KCNA reports.")
    draw.multiline_text((EDGE, top + 96), deck, font=DECKFONT, fill=INK,
                        spacing=4)
    cx = EDGE
    for chip in FACT_CHIPS:
        w = draw.textlength(chip, font=CHIPFONT) + 18
        draw.rounded_rectangle([cx, top + 168, cx + w, top + 192],
                               radius=11, fill=CHIP_TONE, outline=DIVIDER)
        draw.text((cx + 9, top + 174), chip, font=CHIPFONT, fill=INK)
        cx += w + 10
    draw_lead_art(draw, 616, top, 1000, top + 200)
    draw.text((620, top + 4), "THE BORDER, AT DAWN", font=SMALLB, fill=GREY)


def lonlat_to_xy(lon, lat, x0, y0, x1, y1):
    """Equirectangular projection into the map rectangle."""
    x = x0 + (lon + 180.0) / 360.0 * (x1 - x0)
    y = y0 + (75.0 - lat) / 135.0 * (y1 - y0)
    return x, y


def draw_map(draw):
    top = 300
    section_rule(draw, EDGE, top,
                 "THE WORLD AT A GLANCE  —  10 PLACES TO WATCH")
    mx0, my0, mx1, my1 = EDGE, top + 26, 620, top + 204
    draw.rectangle([mx0, my0, mx1, my1], fill=SEA_TONE, outline=DIVIDER)
    for cx, cy, rx, ry in [(150, 402, 92, 32), (305, 388, 112, 40),
                           (472, 402, 118, 38), (582, 442, 68, 26),
                           (208, 462, 68, 22), (522, 466, 88, 24)]:
        draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=LAND_TONE)
    for gy in (my0 + 44, my0 + 88, my0 + 132):
        draw.line([(mx0, gy), (mx1, gy)], fill=(222, 229, 233), width=1)
    for i, (lon, lat, _name, _note) in enumerate(PINS, start=1):
        px, py = lonlat_to_xy(lon, lat, mx0 + 8, my0 + 8, mx1 - 8, my1 - 8)
        numbered_disc(draw, px, py, i)
    kx = 636
    draw.text((kx, top + 26), "WHERE THE PINS SIT", font=KICKER, fill=INK)
    for i, (_lon, _lat, name, note) in enumerate(PINS, start=1):
        yy = top + 50 + (i - 1) * 17
        numbered_disc(draw, kx + 6, yy + 6, i, radius=6, rim=False)
        draw.text((kx + 20, yy), "%s — %s" % (name, note), font=KEYFONT,
                  fill=INK)


def draw_timeline(draw):
    top = 512
    section_rule(draw, EDGE, top, "4 DECEMBER 2026  —  UTC TIMELINE")
    x0, x1, yline = EDGE + 16, PAGE_W - EDGE - 16, top + 52
    draw.line([(x0, yline), (x1, yline)], fill=INK, width=2)
    for hour in range(0, 25, 3):
        x = x0 + hour / 24.0 * (x1 - x0)
        draw.line([(x, yline - 5), (x, yline + 5)], fill=INK, width=1)
        lab = "%02d:00" % hour
        lw = draw.textlength(lab, font=SMALLB)
        draw.text((x - lw / 2, yline + 10), lab, font=SMALLB, fill=GREY)
    for k, (t, lab) in enumerate(DAY_TICKS):
        hh, mm = t.split(":")
        frac = (int(hh) + int(mm) / 60.0) / 24.0
        x = x0 + frac * (x1 - x0)
        draw.ellipse([x - 5, yline - 5, x + 5, yline + 5], fill=CRIMSON)
        lw = draw.textlength(lab, font=SMALLB)
        dy = -24 if k % 2 == 0 else -40
        draw.text((x - lw / 2, yline + dy), lab, font=SMALLB, fill=INK)


def draw_one_story(draw, x, y, index, story, col_w):
    """One grid cell: pictogram, trust mark, UTC time, region tag, headline."""
    region, t, trust, headline = story
    colour = ACCENTS[region]
    glyph(draw, x + 6, y + 7, index % 5, colour)
    mark_trust(draw, x + 22, y + 7, trust)
    draw.text((x + 32, y), t, font=CLOCKFONT, fill=INK)
    tag = region.split()[0][:4].upper()
    tw = draw.textlength(tag, font=SMALLB)
    draw.text((x + col_w - 4 - tw, y + 1), tag, font=SMALLB, fill=GREY)
    head = shorten(draw, headline, BODYFONT, col_w - 4)
    draw.text((x, y + 14), head, font=BODYFONT, fill=INK)


def draw_grid(draw):
    top = 592
    section_rule(draw, EDGE, top,
                 "40 STORIES  —  10 REGIONS, EVERY ONE DATED  ·  4 DEC 2026")
    starts = [EDGE, 268, 512, 756]
    col_w = 232
    row_h = 34
    for i, story in enumerate(STORIES):
        col = i % 4
        row = i // 4
        draw_one_story(draw, starts[col], top + 28 + row * row_h, i, story,
                       col_w)


LEGEND_ITEMS = [(2, "confirmed by 2+ wires"),
                (1, "one source"),
                (0, "unconfirmed claim")]


def draw_legend_row(draw, x, y):
    """Footer legend: the three trust marks with their meanings.

    Returns nothing; lays the items out left to right from (x, y) with
    the same spacing the footer used inline before this refactor.
    """
    cursor = x
    for level, label in LEGEND_ITEMS:
        mark_trust(draw, cursor + 6, y + 7, level)
        draw.text((cursor + 16, y), label, font=FOOTFONT, fill=INK)
        cursor += 16 + draw.textlength(label, font=FOOTFONT) + 22


def draw_footer(draw):
    top = 966
    draw.line([(EDGE, top), (PAGE_W - EDGE, top)], fill=INK, width=2)
    y = top + 10
    draw.text((EDGE, y), "HOW TO READ THE MARKS:", font=KICKER, fill=INK)
    draw_legend_row(draw, EDGE + 212, y)
    draw.text((EDGE, y + 22),
              "Sources: Reuters · AP · AFP · DW · WSJ · RNZ · NZ Herald · PTI  —  The World in One Page · 4 Dec 2026",
              font=FOOTFONT, fill=GREY)
    draw.text((EDGE, y + 40),
              "Lead illustration drawn for this page. All 40 stories dated 4 December 2026 (UTC).",
              font=FOOTFONT, fill=GREY)


def build_page():
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_lead(draw)
    draw_map(draw)
    draw_timeline(draw)
    draw_grid(draw)
    draw_footer(draw)
    return img


def main():
    img = build_page()
    img.save(OUT, format="PNG")
    digest = hashlib.sha256(OUT.read_bytes()).hexdigest()
    print("wrote %s (%d bytes, sha256 %s)"
          % (OUT, OUT.stat().st_size, digest))


if __name__ == "__main__":
    main()
