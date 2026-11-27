#!/usr/bin/env python3
"""news-image-20261126 acct1 — Thursday 26 November 2026, 37 stories, 8 regions.
PIL only, fully deterministic. Writes entry.png (1024x1024, <=1 MiB).
House formula: broadsheet masthead, UTC strip, numbers strip, 3 big heroes +
6 bigger small heroes, world map with numbered dots, ALSO list, DATE CHECK.
Every story below happened or was first reported on 26 Nov 2026 (verified
against Reuters/AP/CNN/Al Jazeera/KCNA/Consilium/Chess.com on 27 Nov 2026).
"""
from PIL import Image, ImageDraw, ImageFont
import hashlib
import random

W, H = 1024, 1024
MX = 14
CW = W - 2 * MX

NAVY = (16, 24, 44)
INK = (30, 30, 30)
RED = (178, 34, 34)
PAPER = (250, 246, 235)
CREAM = (252, 250, 244)
TAN = (222, 210, 185)
GREY = (110, 110, 110)
TEAL = (0, 128, 128)
BLUE = (30, 80, 160)
OCHRE = (180, 140, 40)
GREEN = (34, 120, 60)
ORANGE = (220, 110, 20)
PURPLE = (110, 60, 160)
OCEAN = (28, 96, 110)
SKY = (170, 205, 225)
SEA = (30, 70, 110)
DARK = (20, 26, 40)
GOLD = (200, 160, 60)
WHITE = (255, 255, 255)
YELLOW = (255, 210, 90)

LIB = "/usr/share/fonts/truetype/liberation/"


def mk_font(size, bold=False, italic=False, serif=False):
    if serif:
        name = "LiberationSerif-Bold.ttf" if bold else (
            "LiberationSerif-Italic.ttf" if italic else "LiberationSerif-Regular.ttf")
    else:
        name = "LiberationSans-Bold.ttf" if bold else (
            "LiberationSans-Italic.ttf" if italic else "LiberationSans-Regular.ttf")
    try:
        return ImageFont.truetype(LIB + name, size)
    except Exception:
        return ImageFont.load_default()


def measure(d, text, font):
    return d.textlength(text, font=font)


def wrap_text(d, text, font, width):
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if measure(d, trial, font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def shrink_font(d, text, maxw, start, floor=7, bold=False, italic=False, serif=False):
    size = start
    while size > floor and measure(d, text, mk_font(size, bold, italic, serif)) > maxw:
        size -= 1
    return mk_font(size, bold, italic, serif)


def hline(d, x, y, w, colour, thick=2):
    d.rectangle([x, y, x + w, y + thick - 1], fill=colour)


def badge_num(d, cx, cy, n, r=11):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=WHITE, width=2)
    f = mk_font(13, bold=True)
    t = str(n)
    d.text((cx - measure(d, t, f) / 2, cy - 7), t, font=f, fill=WHITE)


TOPBAR = ("THE WORLD IN ONE DAY  \u00b7  37 STORIES  \u00b7  8 REGIONS  \u00b7  16 FIELDS"
          "  \u00b7  ALL FIRST REPORTED ON THURSDAY 26 NOVEMBER 2026")
TITLE = "Thursday 26 November 2026"
SUBHEAD = ("Macy's 100th parade washed out  \u00b7  Gaza strikes kill Hamas minister  "
           "\u00b7  EU summit ends with no budget deal")

REGIONS = [("N. AMERICA", 7, NAVY), ("LATIN AM.", 2, TEAL), ("EUROPE", 9, BLUE),
           ("MIDDLE EAST", 6, RED), ("N. AFRICA", 1, OCHRE),
           ("SUB-SAH. AFRICA", 1, GREEN), ("SOUTH ASIA", 2, ORANGE),
           ("EAST & SE ASIA", 9, PURPLE)]
REGION_COLOUR = {name: col for name, _, col in REGIONS}

FIELDS = [("War", 5), ("Security", 7), ("Diplomacy", 5), ("Justice", 3),
          ("Sport", 2), ("Tech", 2), ("Defence", 2), ("Culture", 2),
          ("Disaster", 2), ("Economy", 1), ("Trade", 1), ("Migration", 1),
          ("Politics", 1), ("Health", 1), ("Transport", 1), ("Markets", 1)]

NUMBERS = [("37", "STORIES ON THE PAGE"), ("100th", "MACY'S PARADE"),
           ("250,000+", "WITHOUT POWER"), ("112", "DRONES OVER UKRAINE"),
           ("3.25%", "BANK OF KOREA RATE"), ("60", "MOVES, GAME 3 DRAW")]

UTC_LABEL = "THE DAY IN UTC"
UTC_EVENTS = [("01:00", "IDF STRIKE, DEIR AL-BALAH"),
              ("04:00", "IDF: HAMAS MAN HIT"),
              ("10:00", "EURO SUMMIT OPENS"),
              ("11:00", "METSOLA SPEAKS"),
              ("13:22", "WREATH AT TAJ"),
              ("16:19", "GAZA TOLL: 9 KILLED"),
              ("17:54", "KATZ THREATENS OFFENSIVE"),
              ("19:30", "MUMBAI VIGIL")]

# --- 3 big heroes -----------------------------------------------------------
BIG = [
    dict(num=1, art="parade", region="N. AMERICA", place="NEW YORK \u00b7 WEATHER",
         status="CONFIRMED",
         head="MACY'S 100TH PARADE WASHED OUT BY NOR'EASTER",
         body=("First weather postponement in 100 years: the march moves to "
               "Sat 28 Nov, 8:30am. The storm knocks out power for 250,000+ "
               "from New Jersey to North Carolina."),
         why=("The parade is Thanksgiving's centrepiece \u2014 and the storm "
              "is the day's biggest American story."),
         src="WSJ / CNN / NBC"),
    dict(num=2, art="gaza", region="MIDDLE EAST", place="GAZA \u00b7 WAR",
         status="CONFIRMED",
         head="ISRAEL KILLS 9 IN GAZA, INCLUDING HAMAS MINISTER",
         body=("Overnight strikes kill deputy education minister Khaled Abu "
               "Nada and his wife in Deir al-Balah \u2014 a third straight "
               "night of attacks despite the year-old ceasefire."),
         why=("Netanyahu says about 80 Hamas men were killed in a month; "
              "the ceasefire is fraying in public."),
         src="Reuters / CNN"),
    dict(num=3, art="eu", region="EUROPE", place="BRUSSELS \u00b7 DIPLOMACY",
         status="CONFIRMED",
         head="EU SUMMIT ENDS EARLY: NO BUDGET DEAL",
         body=("Leaders quit Thursday with no deal on the \u20ac1.78tn budget "
               "or the \u20ac45bn Ukraine loan; the Council names Pablo "
               "Hern\u00e1ndez de Cos as the next ECB chief."),
         why=("The deadlock now runs to a December deadline \u2014 and "
              "Ukraine's 2027 funding is still only a proposal."),
         src="Consilium / Euronews"),
]

# --- 6 small heroes, drawn BIGGER -------------------------------------------
MED = [
    dict(num=4, art="refinery", region="MIDDLE EAST",
         place="JAZAN, SAUDI ARABIA \u00b7 WAR", status="REPORTED",
         head="PROJECTILE HITS JAZAN REFINERY; 1 WORKER KILLED",
         body=("Houthi attacks widen to Saudi's Red Sea coast; the coalition "
               "says it downed a drone near Jeddah and missiles over Riyadh."),
         src="CNN / Reuters", badge="1 KILLED"),
    dict(num=5, art="bank", region="EAST & SE ASIA", place="SEOUL \u00b7 ECONOMY",
         status="CONFIRMED",
         head="BANK OF KOREA LIFTS RATE TO 3.25%",
         body=("Third hike this year \u2014 a two-year high \u2014 as the AI "
               "boom fuels growth and inflation. KOSPI +0.29% to 4,711."),
         src="WSJ / Reuters", badge="3.25%"),
    dict(num=6, art="chess", region="EUROPE", place="GENEVA \u00b7 SPORT",
         status="CONFIRMED",
         head="GUKESH\u2013SINDAROV GAME 3: 60-MOVE DRAW",
         body=("Gukesh's Berlin surprise earns a 50-minute clock lead, but "
               "Sindarov holds; the match stands level 1.5\u20131.5. Game 4 "
               "is on Saturday."),
         src="Chess.com", badge="1.5\u20131.5"),
    dict(num=7, art="cairo", region="N. AFRICA", place="GIZA \u00b7 JUSTICE",
         status="CONFIRMED",
         head="CAIRO: DRIVER HELD OVER TANKER FIRE THAT KILLED 31",
         body=("Lawmakers demand accountability a day after the Ring Road "
               "inferno; the health minister visits the injured in hospital."),
         src="Reuters / AP", badge="31 DEAD"),
    dict(num=8, art="mumbai", region="SOUTH ASIA", place="MUMBAI \u00b7 SECURITY",
         status="CONFIRMED",
         head="MUMBAI MARKS 18 YEARS SINCE 26/11",
         body=("Tributes at the Taj and Gateway of India for the 166 killed "
               "in 2008; the city is on high alert; an NSG vigil at 19:30."),
         src="ANI / IANS", badge="166 LIVES"),
    dict(num=9, art="kim", region="EAST & SE ASIA", place="PYONGYANG \u00b7 SECURITY",
         status="REPORTED",
         head="KIM TOURS NUCLEAR SITES, ORDERS WIDER DEPLOYMENT",
         body=("KCNA: Kim inspects warheads and enrichment plants and calls "
               "tactical-nuclear deployment across domains \u201curgent\u201d."),
         src="KCNA / NK News", badge="KCNA"),
]

# --- ALSO list: stories 10-37 (2 columns x 14 rows) -------------------------
ALSO = [
    (10, "THANKSGIVING DAY: US MARKETS SHUT"),
    (11, "TRUMP DEMANDS GDP DATA PROBE"),
    (12, "TAIWAN: 15% US TARIFF TO STAND"),
    (13, "IRGC: SUPERTANKER HIT BY MINE"),
    (14, "KYIV MALL HIT; 7 HURT IN STRIKE"),
    (15, "UKRAINE HIT 15 REFINERIES IN NOV"),
    (16, "BOGOR MINE FLOOD: 13 DEAD, 13 LOST"),
    (17, "UK MIGRATION 77,000, LOWEST SINCE \u201997"),
    (18, "GERMANY HELD 2 OVER SYNAGOGUE PLOT"),
    (19, "FINCEN BREACH; FIRST AI-AGENT HACKS"),
    (20, "GAO: MUNITIONS TAKE YEARS TO REBUILD"),
    (21, "KUSHNER URGES NETANYAHU ON CEASEFIRE"),
    (22, "COLOMBIA SIEGE ENDS; 20 HOSTAGES FREE"),
    (23, "PHILIPPINES COMMISSIONS 3 SHIPS"),
    (24, "US\u2013VENEZUELA CARTEL PACT BEGINS"),
    (25, "MALAYSIA SUES GOOGLE FOR $146M"),
    (26, "BANGKOK OIL BLAZE; EVACUATION"),
    (27, "KENYA HALTS EBOLA FACILITY PLAN"),
    (28, "IRAQ JAILS 11 FOR OIL SMUGGLING"),
    (29, "ESTONIA TO SHUT ITS BORDERS"),
    (30, "MIAMI GROUND STOP: FEDEX JET OFF RUNWAY"),
    (31, "NFL: BEARS AT LIONS ON THANKSGIVING"),
    (32, "KOSPI +0.29%; BRENT \u22123.9% TO $90.94"),
    (33, "TAIWAN NAVY SPY JAILED 6 YEARS"),
    (34, "JAISHANKAR MEETS MAURITIUS AT IORA"),
    (35, "UN CONDEMNS SUDAN DRONE STRIKES"),
    (36, "LUKASHENKO OFFERS ZELENSKY A LIFT"),
    (37, "UK CHIEF VISITS UKRAINE FRONTLINE"),
]

DATE_CHECK = ("DATE CHECK \u2014 LEFT OUT (earlier): Trump tariffs on 14 economies "
    "(25 Nov); Houthi claim on Ras Tanura (25 Nov); Iran claims 2 US drones downed "
    "(24 Nov); Dow 50,183 \u00b7 Nvidia \u22123.9% (25 Nov close); US Q3 GDP 4.3% "
    "(25 Nov); FCC clears SpaceX 1m satellites (25 Nov); Cairo tanker fire, 31 dead "
    "(25 Nov); RSF strikes kill 19, Blue Nile (24 Nov); Senegal regain AFCON title "
    "(24 Nov); Pakistan's first astronaut docks at Tiangong (25 Nov). "
    "NOT YET (after cutoff): Macy's parade itself (Sat 28 Nov); Gukesh\u2013Sindarov "
    "Game 4 (Sat 28 Nov); EU summit day 2 (Fri 27 Nov).")

FOOTER_GUARANTEE = ("EVERY STORY HERE HAPPENED OR WAS FIRST REPORTED ON "
                    "THURSDAY 26 NOVEMBER 2026 \u2014 NOTHING OLDER, NOTHING LATER.")
FOOTER_SOURCES = ("Sources: Reuters, AP, CNN, Al Jazeera, AFP, DW, Chess.com, Xinhua, "
                  "Korea Times, Consilium, KCNA  \u00b7  Image: 1024 \u00d7 1024  \u00b7  "
                  "37 stories, 8 regions, 16 fields.")
FOOTER_LEGEND = ("STATUS LEGEND:  CONFIRMED = verified by multiple sources   \u00b7   "
                 "REPORTED = press report, not yet independently confirmed   \u00b7   "
                 "CLAIM = one side's account")

# map dots: (story number, longitude, latitude)
MAP_DOTS = [(1, -74.0, 40.7), (2, 34.5, 31.4), (3, 4.4, 50.8), (4, 42.5, 16.9),
            (5, 127.0, 37.5), (6, 6.1, 46.2), (7, 31.2, 30.0), (8, 72.8, 19.1),
            (9, 125.8, 39.0), (10, -100.0, 40.0), (11, -77.6, 38.9),
            (12, 121.6, 25.0), (13, 56.2, 26.2), (14, 30.5, 50.5),
            (15, 37.6, 55.8), (16, 106.8, -6.6), (17, -0.1, 51.5),
            (18, 7.0, 50.9), (19, -77.0, 39.4), (20, -76.4, 38.9),
            (21, 35.2, 31.8), (22, -74.0, 4.6), (23, 121.0, 14.6),
            (24, -66.9, 10.5), (25, 101.7, 3.1), (26, 100.5, 13.8),
            (27, 36.8, -1.3), (28, 44.4, 33.3), (29, 24.8, 59.4),
            (30, -80.2, 25.8), (31, -83.0, 42.3), (32, 126.5, 37.0),
            (33, 121.0, 24.5), (34, 77.2, 28.6), (35, 34.5, 11.8),
            (36, 27.6, 53.9), (37, 31.0, 50.0)]

# simplified smooth-coastline continent outlines (lon, lat), hand-drawn
CONTINENTS = [
    # North America
    [(-168, 66), (-150, 70), (-135, 69), (-125, 71), (-112, 68), (-100, 69),
     (-88, 68), (-80, 66), (-70, 62), (-60, 58), (-55, 52), (-53, 47),
     (-60, 43), (-68, 41), (-74, 39), (-76, 35), (-81, 31), (-84, 27),
     (-87, 24), (-90, 21), (-94, 18), (-97, 16), (-104, 20), (-110, 24),
     (-114, 29), (-120, 34), (-124, 40), (-126, 48), (-132, 56), (-148, 60),
     (-162, 60)],
    # South America
    [(-79, 9), (-72, 11), (-64, 10), (-58, 6), (-52, 4), (-50, 0), (-44, -3),
     (-38, -8), (-35, -14), (-39, -20), (-42, -25), (-48, -30), (-52, -34),
     (-58, -38), (-66, -40), (-70, -38), (-73, -32), (-71, -24), (-75, -16),
     (-78, -8), (-81, -2), (-80, 4)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (0, 50), (2, 51),
     (5, 53), (8, 55), (10, 58), (13, 56), (18, 56), (21, 59), (24, 60),
     (28, 62), (30, 66), (26, 69), (20, 70), (14, 71), (8, 70), (5, 68),
     (2, 64), (-2, 60), (-5, 58), (-8, 55), (-10, 52), (-10, 46), (-9, 40),
     (-6, 37)],
    # Africa
    [(-6, 35), (0, 36), (8, 37), (12, 34), (20, 32), (28, 31), (32, 31),
     (35, 28), (34, 24), (36, 20), (38, 15), (40, 11), (44, 11), (48, 11),
     (51, 12), (51, 10), (46, 5), (41, 0), (40, -6), (38, -12), (36, -18),
     (33, -26), (28, -32), (20, -35), (16, -30), (13, -22), (12, -16),
     (13, -10), (9, -2), (9, 4), (4, 6), (-2, 5), (-8, 5), (-13, 8),
     (-16, 12), (-17, 15), (-16, 20), (-15, 25), (-10, 30)],
    # Middle East / Arabia
    [(35, 36), (38, 36), (42, 35), (44, 32), (47, 30), (50, 29), (52, 26),
     (55, 24), (57, 22), (56, 18), (53, 15), (48, 14), (44, 13), (42, 15),
     (40, 18), (39, 22), (37, 26), (35, 30), (34, 32)],
    # South Asia
    [(66, 25), (70, 24), (72, 20), (75, 15), (77, 10), (80, 8), (80, 12),
     (84, 18), (88, 21), (91, 22), (93, 20), (94, 17), (92, 22), (89, 25),
     (86, 26), (82, 27), (78, 28), (74, 30), (70, 28)],
    # East + SE Asia
    [(95, 28), (98, 26), (100, 22), (102, 18), (104, 12), (106, 10),
     (104, 8), (101, 6), (100, 2), (98, -4), (101, -2), (104, 1), (106, 4),
     (108, 10), (110, 14), (112, 18), (114, 22), (117, 24), (120, 26),
     (122, 30), (124, 32), (127, 34), (130, 36), (132, 38), (136, 40),
     (140, 42), (142, 44), (140, 46), (136, 44), (132, 43), (128, 40),
     (124, 38), (120, 36), (116, 34), (112, 32), (108, 30), (104, 28),
     (100, 26)],
    # Australia
    [(114, -22), (118, -20), (122, -17), (126, -14), (130, -12), (134, -12),
     (136, -15), (140, -17), (142, -11), (146, -14), (150, -20), (153, -24),
     (153, -28), (150, -32), (146, -37), (140, -38), (136, -35), (132, -32),
     (128, -32), (124, -33), (120, -34), (116, -32), (114, -28)],
]


# --- flat-vector illustrations (each on its own layer, clipped on paste) ------
import math


def layer(w, h, bg):
    im = Image.new("RGB", (w, h), bg)
    return im, ImageDraw.Draw(im)


def star5(d, cx, cy, r, fill):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)


def ellipse_arc(d, cx, cy, rx, ry, rot, fill, width=2):
    pts = []
    for k in range(73):
        a = 2 * math.pi * k / 72
        x, y = rx * math.cos(a), ry * math.sin(a)
        xr = x * math.cos(rot) - y * math.sin(rot)
        yr = x * math.sin(rot) + y * math.cos(rot)
        pts.append((cx + xr, cy + yr))
    for i in range(len(pts) - 1):
        d.line([pts[i], pts[i + 1]], fill=fill, width=width)


def art_parade(w, h):
    im, d = layer(w, h, (148, 168, 190))
    rnd = random.Random(26)
    for _ in range(26):  # rain streaks
        x = rnd.randint(0, w)
        y = rnd.randint(0, h)
        d.line([(x, y), (x - 5, y + 12)], fill=(200, 210, 225), width=1)
    for i, bh in enumerate((26, 34, 22, 30, 18)):  # skyline
        x0 = 6 + i * 64
        d.rectangle([x0, h - bh, x0 + 52, h], fill=NAVY)
        for wy in range(h - bh + 5, h - 4, 9):
            d.rectangle([x0 + 6, wy, x0 + 12, wy + 4], fill=YELLOW)
    balloons = [(70, 34, 26, RED), (160, 26, 30, GOLD), (258, 36, 24, BLUE)]
    for cx, cy, r, col in balloons:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col, outline=WHITE, width=2)
        d.ellipse([cx - r + 6, cy - r + 5, cx - r + 14, cy - r + 13], fill=WHITE)
        d.line([(cx - 4, cy + r), (cx - 4, cy + r + 16)], fill=INK, width=1)
        d.line([(cx + 4, cy + r), (cx + 4, cy + r + 16)], fill=INK, width=1)
        d.rectangle([cx - 7, cy + r + 16, cx + 7, cy + r + 24], fill=(120, 80, 40))
    return im


def art_gaza(w, h):
    im, d = layer(w, h, (16, 16, 36))
    rnd = random.Random(3)
    for _ in range(28):
        x = rnd.randint(4, w - 4)
        y = rnd.randint(4, int(h * 0.5))
        d.ellipse([x, y, x + 2, y + 2], fill=WHITE)
    d.ellipse([int(w * 0.80), 6, int(w * 0.94), 22], fill=(240, 230, 180))
    for i, bh in enumerate((30, 44, 26, 38, 32)):  # buildings
        x0 = 8 + i * 62
        d.rectangle([x0, h - bh, x0 + 50, h], fill=(12, 12, 24))
        for wy in range(h - bh + 6, h - 4, 10):
            d.rectangle([x0 + 6, wy, x0 + 12, wy + 5], fill=(255, 200, 80))
    d.rectangle([int(w * 0.90), int(h * 0.28), int(w * 0.93), h], fill=(12, 12, 24))
    d.polygon([(int(w * 0.88), int(h * 0.28)), (int(w * 0.95), int(h * 0.28)),
               (int(w * 0.915), int(h * 0.14))], fill=(12, 12, 24))
    for i in range(4):  # smoke column
        d.ellipse([int(w * 0.55) + i * 8, 10 + i * 10, int(w * 0.55) + i * 8 + 18,
                   26 + i * 10], fill=(90, 90, 100))
    return im


def art_eu(w, h):
    im, d = layer(w, h, (20, 50, 130))
    cx, cy, rr = int(w * 0.24), int(h * 0.42), 24
    for k in range(12):
        a = -math.pi / 2 + k * math.pi / 6
        star5(d, cx + rr * math.cos(a), cy + rr * math.sin(a), 5, GOLD)
    d.ellipse([cx - 58, cy + 28, cx + 58, h - 4], fill=(235, 230, 215),
              outline=NAVY, width=2)  # round table
    d.ellipse([cx - 58, cy + 28, cx + 58, cy + 46], fill=(250, 246, 235))
    for i, col in enumerate((BLUE, RED, GREEN, ORANGE, PURPLE, TEAL)):
        x0 = cx - 48 + i * 17
        d.rectangle([x0, cy + 52, x0 + 12, cy + 64], fill=col, outline=WHITE, width=1)
    d.rectangle([int(w * 0.62), int(h * 0.55), w - 8, h], fill=(200, 200, 210))
    for i in range(4):  # columns of the Berlaymont block
        x0 = int(w * 0.64) + i * 16
        d.rectangle([x0, int(h * 0.62), x0 + 8, h - 6], fill=NAVY)
    d.rectangle([int(w * 0.62), int(h * 0.48), w - 8, int(h * 0.55)], fill=NAVY)
    return im


def art_refinery(w, h):
    im, d = layer(w, h, (46, 36, 58))
    d.rectangle([0, int(h * 0.72), w, h], fill=(24, 60, 90))  # sea
    for i in range(4):
        d.line([(0, int(h * 0.78) + i * 5), (w, int(h * 0.78) + i * 5)],
               fill=(80, 130, 170), width=1)
    d.rectangle([12, int(h * 0.34), 44, int(h * 0.72)], fill=(96, 96, 100))
    d.rectangle([50, int(h * 0.48), 82, int(h * 0.72)], fill=(116, 116, 120))
    d.rectangle([88, int(h * 0.20), 102, int(h * 0.72)], fill=(136, 136, 140))
    d.rectangle([108, int(h * 0.40), 158, int(h * 0.72)], fill=(96, 96, 100))
    for i in range(3):  # flames
        x = 22 + i * 44
        d.polygon([(x, int(h * 0.34)), (x + 8, int(h * 0.14)), (x + 16, int(h * 0.34))],
                  fill=(255, 140, 0))
        d.polygon([(x + 4, int(h * 0.34)), (x + 8, int(h * 0.22)), (x + 12, int(h * 0.34))],
                  fill=YELLOW)
    d.ellipse([int(w * 0.78), 8, int(w * 0.96), 28], fill=(240, 220, 140))
    for i in range(3):  # smoke
        d.ellipse([180 + i * 14, 6 + i * 8, 200 + i * 14, 22 + i * 8],
                  fill=(120, 120, 128))
    return im


def art_bank(w, h):
    im, d = layer(w, h, (232, 226, 208))
    d.polygon([(int(w * 0.10), int(h * 0.42)), (int(w * 0.38), int(h * 0.14)),
               (int(w * 0.66), int(h * 0.42))], fill=NAVY)
    d.ellipse([int(w * 0.33), int(h * 0.20), int(w * 0.43), int(h * 0.38)],
              fill=GOLD, outline=WHITE, width=2)
    for i in range(4):  # columns
        x0 = int(w * 0.12) + i * 40
        d.rectangle([x0, int(h * 0.44), x0 + 14, int(h * 0.82)], fill=(245, 242, 232),
                    outline=NAVY, width=1)
    d.rectangle([int(w * 0.08), int(h * 0.82), int(w * 0.68), int(h * 0.88)],
                fill=NAVY)
    d.rectangle([int(w * 0.06), int(h * 0.88), int(w * 0.70), int(h * 0.94)],
                fill=(150, 140, 120))
    pts = [(int(w * 0.72), int(h * 0.80)), (int(w * 0.80), int(h * 0.62)),
           (int(w * 0.86), int(h * 0.68)), (int(w * 0.94), int(h * 0.42))]
    for i in range(len(pts) - 1):
        d.line([pts[i], pts[i + 1]], fill=RED, width=4)
    d.polygon([(int(w * 0.94), int(h * 0.42)), (int(w * 0.94) - 12, int(h * 0.42)),
               (int(w * 0.94), int(h * 0.42) - 12)], fill=RED)
    for i in range(3):  # coins
        d.ellipse([int(w * 0.74) + i * 6, int(h * 0.84) - i * 7,
                   int(w * 0.74) + i * 6 + 26, int(h * 0.84) - i * 7 + 8],
                  fill=GOLD, outline=(150, 110, 20), width=1)
    return im


def art_chess(w, h):
    im, d = layer(w, h, (38, 66, 46))
    sq = w // 8
    for c in range(8):  # board strip
        d.rectangle([c * sq, int(h * 0.30), (c + 1) * sq, int(h * 0.72)],
                    fill=(240, 230, 205) if c % 2 == 0 else (30, 30, 30))
    d.rectangle([int(w * 0.16), int(h * 0.18), int(w * 0.30), int(h * 0.30)],
                fill=(245, 245, 245), outline=NAVY, width=2)  # white king base
    d.polygon([(int(w * 0.18), int(h * 0.18)), (int(w * 0.23), int(h * 0.06)),
               (int(w * 0.28), int(h * 0.18))], fill=(245, 245, 245),
              outline=NAVY, width=1)
    d.ellipse([int(w * 0.215), int(h * 0.02), int(w * 0.245), int(h * 0.08)],
              fill=GOLD, outline=NAVY, width=1)
    d.rectangle([int(w * 0.62), int(h * 0.52), int(w * 0.76), int(h * 0.66)],
                fill=(20, 20, 20), outline=WHITE, width=2)  # black pawn base
    d.ellipse([int(w * 0.66), int(h * 0.40), int(w * 0.72), int(h * 0.54)],
              fill=(20, 20, 20), outline=WHITE, width=1)
    d.ellipse([int(w * 0.80), 8, int(w * 0.96), 34], fill=WHITE, outline=NAVY, width=2)
    d.line([(int(w * 0.88), 21), (int(w * 0.88), 12)], fill=NAVY, width=2)
    d.line([(int(w * 0.88), 21), (int(w * 0.94), 24)], fill=NAVY, width=2)
    return im


def art_cairo(w, h):
    im, d = layer(w, h, SKY)
    d.rectangle([0, int(h * 0.68), w, h], fill=(80, 80, 85))  # road
    for x in range(0, w, 26):
        d.rectangle([x, int(h * 0.82), x + 14, int(h * 0.82) + 3], fill=WHITE)
    d.ellipse([int(w * 0.08), 4, int(w * 0.42), int(h * 0.62)], fill=(255, 140, 0))
    d.ellipse([int(w * 0.16), 12, int(w * 0.36), int(h * 0.50)], fill=(255, 220, 60))
    d.rounded_rectangle([int(w * 0.46), int(h * 0.38), int(w * 0.86), int(h * 0.66)],
                        radius=8, fill=(220, 220, 225), outline=NAVY, width=1)
    d.rectangle([int(w * 0.86), int(h * 0.44), int(w * 0.97), int(h * 0.66)],
                fill=(200, 60, 40))
    d.ellipse([int(w * 0.52), int(h * 0.64), int(w * 0.60), int(h * 0.78)], fill=(20, 20, 20))
    d.ellipse([int(w * 0.74), int(h * 0.64), int(w * 0.82), int(h * 0.78)], fill=(20, 20, 20))
    for i in range(3):  # smoke
        d.ellipse([int(w * 0.60) + i * 16, 4 + i * 6, int(w * 0.60) + i * 16 + 18,
                   20 + i * 6], fill=(120, 120, 125))
    return im


def art_mumbai(w, h):
    im, d = layer(w, h, (238, 214, 170))
    d.rectangle([0, int(h * 0.70), w, h], fill=(40, 90, 140))  # sea
    for i in range(4):
        d.line([(0, int(h * 0.76) + i * 6), (w, int(h * 0.76) + i * 6)],
               fill=(120, 170, 210), width=1)
    d.rectangle([int(w * 0.36), int(h * 0.16), int(w * 0.64), int(h * 0.70)],
                fill=(150, 120, 80), outline=NAVY, width=2)  # Gateway block
    d.polygon([(int(w * 0.36), int(h * 0.16)), (int(w * 0.50), int(h * 0.04)),
               (int(w * 0.64), int(h * 0.16))], fill=(150, 120, 80), outline=NAVY)
    d.ellipse([int(w * 0.44), int(h * 0.34), int(w * 0.56), int(h * 0.70)],
              fill=(238, 214, 170), outline=NAVY, width=2)  # arch opening
    d.rectangle([int(w * 0.46), int(h * 0.52), int(w * 0.54), int(h * 0.70)],
                fill=(60, 50, 40))
    for i, bh in enumerate((20, 28, 16)):  # side buildings
        x0 = 8 + i * 30
        d.rectangle([x0, h - bh - 20, x0 + 22, h - 20], fill=(120, 95, 70))
    for i in range(5):  # candles along the water
        x0 = int(w * 0.10) + i * 58
        d.rectangle([x0, int(h * 0.86), x0 + 8, int(h * 0.96)], fill=WHITE)
        d.ellipse([x0 + 1, int(h * 0.80), x0 + 7, int(h * 0.88)], fill=(255, 180, 40))
    return im


def art_kim(w, h):
    im, d = layer(w, h, (24, 24, 40))
    rnd = random.Random(9)
    for _ in range(20):
        x = rnd.randint(4, w - 4)
        y = rnd.randint(4, int(h * 0.4))
        d.ellipse([x, y, x + 2, y + 2], fill=WHITE)
    for i, (x0, wt) in enumerate(((16, 46), (72, 52), (134, 44))):  # towers
        d.polygon([(x0, int(h * 0.86)), (x0 + 8, int(h * 0.30)),
                   (x0 + wt - 8, int(h * 0.30)), (x0 + wt, int(h * 0.86))],
                  fill=(70, 70, 80), outline=(150, 150, 160), width=1)
        d.ellipse([x0 + 6, int(h * 0.26), x0 + wt - 6, int(h * 0.34)],
                  fill=(120, 120, 130))
    cx, cy = int(w * 0.78), int(h * 0.42)
    for rot in (0.0, math.pi / 3, 2 * math.pi / 3):  # atom symbol
        ellipse_arc(d, cx, cy, 34, 13, rot, (120, 200, 255), width=2)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=RED, outline=WHITE, width=1)
    star5(d, int(w * 0.90), int(h * 0.16), 8, RED)
    return im


ART = {"parade": art_parade, "gaza": art_gaza, "eu": art_eu,
       "refinery": art_refinery, "bank": art_bank, "chess": art_chess,
       "cairo": art_cairo, "mumbai": art_mumbai, "kim": art_kim}


# --- page sections ------------------------------------------------------------
HERO_H = 258
MED_H = 152
BIG_ART_H = 118
MED_ART_H = 72


def draw_topbar(d, y):
    d.rectangle([MX, y, MX + CW, y + 14], fill=NAVY)
    f = shrink_font(d, TOPBAR, CW - 12, 10, bold=True)
    d.text((MX + (CW - measure(d, TOPBAR, f)) / 2, y + 2), TOPBAR, font=f, fill=WHITE)
    return y + 14


def draw_masthead(d, y):
    f1 = shrink_font(d, TITLE, CW - 20, 52, bold=True, serif=True)
    d.text((MX + (CW - measure(d, TITLE, f1)) / 2, y), TITLE, font=f1, fill=NAVY)
    f2 = shrink_font(d, SUBHEAD, CW - 20, 13, italic=True, serif=True)
    d.text((MX + (CW - measure(d, SUBHEAD, f2)) / 2, y + 52), SUBHEAD, font=f2,
           fill=RED)
    return y + 66


def draw_chips(d, y):
    size = 10
    while size > 7:
        f = mk_font(size, bold=True)
        tot = -6
        for name, n, _ in REGIONS:
            tot += measure(d, f"{name} {n}", f) + 18 + 6
        if tot <= CW:
            break
        size -= 1
    f = mk_font(size, bold=True)
    x = MX
    for name, n, col in REGIONS:
        t = f"{name} {n}"
        wd = measure(d, t, f) + 18
        d.rounded_rectangle([x, y, x + wd, y + 18], radius=9, fill=col)
        d.text((x + 9, y + (18 - size) / 2 - 1), t, font=f, fill=WHITE)
        x += wd + 6
    return y + 18


def draw_fields(d, y):
    lab = "16 FIELDS"
    fl = mk_font(10, bold=True)
    d.text((MX, y + 2), lab, font=fl, fill=RED)
    txt = "  \u00b7  ".join(f"{n} {c}" for n, c in FIELDS)
    f = shrink_font(d, txt, CW - measure(d, lab, fl) - 14, 9)
    d.text((MX + measure(d, lab, fl) + 8, y + 3), txt, font=f, fill=INK)
    return y + 16


def draw_numbers(d, y):
    hline(d, MX, y, CW, NAVY)
    colw = CW / 6
    for i, (num, lab) in enumerate(NUMBERS):
        cx = MX + colw * i + colw / 2
        f1 = mk_font(20, bold=True)
        d.text((cx - measure(d, num, f1) / 2, y + 3), num, font=f1, fill=RED)
        f2 = mk_font(8, bold=True)
        d.text((cx - measure(d, lab, f2) / 2, y + 27), lab, font=f2, fill=NAVY)
    hline(d, MX, y + 38, CW, NAVY)
    return y + 40


def draw_utc(d, y):
    d.rectangle([MX, y, MX + CW, y + 22], fill=NAVY)
    size = 9
    while size > 7:
        fl = mk_font(size, bold=True)
        tot = measure(d, UTC_LABEL, fl) + 22
        for t, ev in UTC_EVENTS:
            tot += measure(d, t, fl) + 4 + measure(d, ev, fl) + 14
        if tot <= CW - 16:
            break
        size -= 1
    fl = mk_font(size, bold=True)
    x = MX + 8
    d.text((x, y + (22 - size) / 2 - 1), UTC_LABEL, font=fl, fill=WHITE)
    x += measure(d, UTC_LABEL, fl) + 12
    for i, (t, ev) in enumerate(UTC_EVENTS):
        d.text((x, y + (22 - size) / 2 - 1), t, font=fl, fill=(255, 120, 120))
        x += measure(d, t, fl) + 4
        d.text((x, y + (22 - size) / 2 - 1), ev, font=fl, fill=WHITE)
        x += measure(d, ev, fl)
        if i < len(UTC_EVENTS) - 1:
            d.text((x, y + (22 - size) / 2 - 1), "  \u00b7  ", font=fl,
                   fill=(150, 150, 150))
            x += measure(d, "  \u00b7  ", fl)
    return y + 22


def draw_hero(d, x, y, w, hero):
    img = ART[hero["art"]](w, BIG_ART_H)
    d._image.paste(img, (x, y))
    badge_num(d, x + 16, y + 16, hero["num"])
    if hero["num"] == 1:  # TOP STORY ribbon
        rw, rh = 92, 16
        d.rectangle([x + w - rw - 4, y + 6, x + w - 4, y + 6 + rh], fill=RED,
                    outline=WHITE, width=1)
        f = mk_font(9, bold=True)
        d.text((x + w - 4 - rw / 2 - measure(d, "TOP STORY", f) / 2, y + 7),
               "TOP STORY", font=f, fill=WHITE)
    col = REGION_COLOUR[hero["region"]]
    d.rectangle([x, y + BIG_ART_H, x + w, y + BIG_ART_H + 14], fill=col)
    f = mk_font(9, bold=True)
    d.text((x + 4, y + BIG_ART_H + 2), hero["place"], font=f, fill=WHITE)
    st = hero["status"]
    sfill = WHITE if st == "CONFIRMED" else YELLOW
    d.text((x + w - 4 - measure(d, st, f), y + BIG_ART_H + 2), st, font=f, fill=sfill)
    yy = y + BIG_ART_H + 18
    fh = mk_font(15, bold=True, serif=True)
    for ln in wrap_text(d, hero["head"], fh, w - 8)[:2]:
        d.text((x + 4, yy), ln, font=fh, fill=NAVY)
        yy += 17
    yy += 2
    fb = mk_font(10)
    for ln in wrap_text(d, hero["body"], fb, w - 8)[:3]:
        d.text((x + 4, yy), ln, font=fb, fill=INK)
        yy += 12
    yy += 2
    d.text((x + 4, yy), "WHY IT MATTERS", font=mk_font(9, bold=True), fill=RED)
    yy += 12
    fi = mk_font(10, italic=True)
    for ln in wrap_text(d, hero["why"], fi, w - 8)[:2]:
        d.text((x + 4, yy), ln, font=fi, fill=INK)
        yy += 12
    yy += 2
    d.text((x + 4, yy), hero["src"], font=mk_font(8), fill=GREY)
    return y + HERO_H


def draw_medium(d, x, y, w, m):
    img = ART[m["art"]](w, MED_ART_H)
    d._image.paste(img, (x, y))
    badge_num(d, x + 14, y + 14, m["num"], r=10)
    fb = mk_font(8, bold=True)
    bw = measure(d, m["badge"], fb) + 8
    d.rectangle([x + w - 4 - bw, y + 4, x + w - 4, y + 17], fill=RED)
    d.text((x + w - 8 - measure(d, m["badge"], fb), y + 6), m["badge"], font=fb,
           fill=WHITE)
    col = REGION_COLOUR[m["region"]]
    d.rectangle([x, y + MED_ART_H, x + w, y + MED_ART_H + 13], fill=col)
    f = mk_font(7, bold=True)
    d.text((x + 4, y + MED_ART_H + 3), m["place"], font=f, fill=WHITE)
    st = m["status"]
    sfill = WHITE if st == "CONFIRMED" else YELLOW
    d.text((x + w - 4 - measure(d, st, f), y + MED_ART_H + 3), st, font=f, fill=sfill)
    yy = y + MED_ART_H + 17
    fh = mk_font(12, bold=True)
    for ln in wrap_text(d, m["head"], fh, w - 8)[:2]:
        d.text((x + 4, yy), ln, font=fh, fill=NAVY)
        yy += 14
    yy += 2
    fb2 = mk_font(9)
    for ln in wrap_text(d, m["body"], fb2, w - 8)[:2]:
        d.text((x + 4, yy), ln, font=fb2, fill=INK)
        yy += 11
    yy += 2
    d.text((x + 4, yy), m["src"], font=mk_font(8), fill=GREY)
    return y + MED_H


def draw_map(d, x, y, w, h):
    im = Image.new("RGB", (w, h), (238, 232, 216))
    md = ImageDraw.Draw(im)
    md.rectangle([0, 0, w - 1, h - 1], outline=(180, 170, 150), width=1)
    for lon in range(-180, 181, 30):
        px = (lon + 180) / 360 * w
        md.line([(px, 0), (px, h)], fill=(215, 208, 195), width=1)
    for lat in range(-60, 91, 30):
        py = (85 - lat) / 145 * h
        md.line([(0, py), (w, py)], fill=(215, 208, 195), width=1)

    def proj(lon, lat):
        return ((lon + 180) / 360 * w, (85 - lat) / 145 * h)

    for poly in CONTINENTS:
        md.polygon([proj(lon, lat) for lon, lat in poly], fill=TAN,
                   outline=(160, 150, 130))
    f = mk_font(6, bold=True)
    for n, lon, lat in MAP_DOTS:
        px, py = proj(lon, lat)
        md.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=WHITE, width=1)
        t = str(n)
        md.text((px - measure(md, t, f) / 2, py - 3.5), t, font=f, fill=WHITE)
    d._image.paste(im, (x, y))


def draw_bottom(d, y, h):
    fT = mk_font(10, bold=True)
    d.text((MX, y), "WHERE IT HAPPENED", font=fT, fill=NAVY)
    ax = MX + 310
    aw = CW - 310
    d.text((ax, y), "ALSO ON 26 NOVEMBER \u2014 28 MORE STORIES", font=fT, fill=NAVY)
    hline(d, MX, y + 13, CW, NAVY)
    map_h = h - 15 - 36
    draw_map(d, MX, y + 16, 300, map_h)
    ly = y + 16 + map_h + 4
    d.text((MX, ly), "DOTS = STORY NUMBERS \u00b7 COLOURS = REGIONS",
           font=mk_font(7, bold=True), fill=GREY)
    ly += 11
    f7 = mk_font(7)
    for row in (REGIONS[:4], REGIONS[4:]):
        xx = MX
        for name, n, col in row:
            d.rectangle([xx, ly + 1, xx + 7, ly + 8], fill=col)
            xx += 8
            t = f"{name} {n}"
            d.text((xx, ly), t, font=f7, fill=INK)
            xx += measure(d, t, f7) + 4
        ly += 10
    colw = (aw - 8) // 2
    for ci in range(2):
        cx = ax + ci * (colw + 8)
        for ri in range(14):
            n, head = ALSO[ci * 14 + ri]
            yy = y + 16 + ri * 10
            fn = mk_font(8, bold=True)
            d.text((cx, yy), f"{n}", font=fn, fill=RED)
            d.text((cx + 16, yy), head, font=mk_font(8), fill=INK)
    return y + h


def draw_datecheck(d, y):
    d.rectangle([MX, y, MX + CW, y + 48], outline=RED, width=1)
    lines = wrap_text(d, DATE_CHECK, mk_font(8), CW - 12)
    yy = y + 3
    for ln in lines[:4]:
        d.text((MX + 6, yy), ln, font=mk_font(8), fill=INK)
        yy += 11
    return y + 48


def draw_footer(d, y):
    f1 = mk_font(9, bold=True)
    d.text((MX + (CW - measure(d, FOOTER_GUARANTEE, f1)) / 2, y), FOOTER_GUARANTEE,
           font=f1, fill=NAVY)
    f2 = mk_font(8)
    d.text((MX + (CW - measure(d, FOOTER_SOURCES, f2)) / 2, y + 11), FOOTER_SOURCES,
           font=f2, fill=GREY)
    d.text((MX + (CW - measure(d, FOOTER_LEGEND, f2)) / 2, y + 22), FOOTER_LEGEND,
           font=f2, fill=INK)
    return y + 32


def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    y = 8
    y = draw_topbar(d, y)
    y += 2
    y = draw_masthead(d, y)
    y += 2
    y = draw_chips(d, y)
    y += 2
    y = draw_fields(d, y)
    y += 2
    y = draw_numbers(d, y)
    y += 2
    y = draw_utc(d, y)
    y += 2
    hw = (CW - 12) // 3
    for i, hero in enumerate(BIG):
        draw_hero(d, MX + i * (hw + 6), y, hw, hero)
    y += HERO_H
    y += 4
    mw = (CW - 12) // 3
    for row in (MED[:3], MED[3:]):
        for i, m in enumerate(row):
            draw_medium(d, MX + i * (mw + 6), y, mw, m)
        y += MED_H
        if row is MED[:3]:
            y += 4
    y += 2
    footer_y = H - 36
    datecheck_y = footer_y - 2 - 48
    bottom_h = datecheck_y - 2 - y
    y = draw_bottom(d, y, bottom_h)
    y += 2
    y = draw_datecheck(d, y)
    y += 2
    y = draw_footer(d, y)
    assert y <= H, f"final y {y} exceeds {H}"
    print("final y:", y)
    img.save("entry.png", format="PNG", optimize=True)
    data = open("entry.png", "rb").read()
    print("size:", len(data), "sha256:", hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    build()
