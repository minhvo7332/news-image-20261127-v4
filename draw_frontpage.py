#!/usr/bin/env python3
"""Render the front page for Friday 27 November 2026.

Draws a one-page newspaper summary of the day's world news with Pillow:
masthead, three lead stories, a numbered world map, a sixteen-story grid
and a ticker of six more items. The output is deterministic: fixed
geometry, fixed fonts, no timestamps, no randomness.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (253, 252, 247)
INK = (17, 17, 17)
SOFT = (84, 84, 84)
RULE = (17, 17, 17)
RED = (185, 28, 28)
SEA = (214, 228, 235)
LAND = (58, 74, 84)
GOLD = (146, 104, 24)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap measured with the real font."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, fill=INK, leading=None):
    """Draw wrapped text, return the y just below the last line."""
    leading = leading or int(fnt.size * 1.22)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# Simplified continent outlines, as (longitude, latitude) pairs.
CONTINENTS = {
    "north_america": [
        (-168, 66), (-150, 70), (-130, 71), (-110, 68), (-95, 66),
        (-85, 62), (-75, 58), (-65, 60), (-60, 52), (-55, 47),
        (-70, 42), (-75, 35), (-80, 32), (-85, 30), (-90, 21),
        (-95, 19), (-105, 22), (-115, 28), (-125, 40), (-125, 49),
        (-140, 60), (-155, 58), (-165, 60),
    ],
    "greenland": [
        (-58, 64), (-45, 60), (-40, 70), (-55, 76), (-68, 76), (-60, 70),
    ],
    "south_america": [
        (-80, 9), (-72, 12), (-62, 10), (-52, 5), (-50, 0), (-40, -5),
        (-35, -8), (-40, -20), (-48, -28), (-55, -35), (-65, -45),
        (-70, -52), (-73, -50), (-73, -40), (-72, -30), (-70, -18),
        (-78, -5), (-80, 2),
    ],
    "africa": [
        (-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31),
        (35, 28), (40, 15), (43, 11), (48, 10), (51, 12), (44, 0),
        (40, -10), (36, -18), (32, -26), (28, -33), (20, -35),
        (15, -27), (12, -18), (9, -2), (9, 4), (-8, 4), (-13, 8),
        (-17, 12),
    ],
    "europe": [
        (-10, 36), (-9, 43), (-2, 48), (-4, 50), (2, 51), (5, 53),
        (8, 57), (10, 59), (18, 56), (21, 55), (24, 59), (28, 60),
        (30, 62), (28, 66), (25, 71), (18, 70), (12, 66), (10, 62),
        (5, 58), (0, 52), (-5, 48), (-9, 43),
    ],
    "asia": [
        (30, 62), (40, 68), (60, 69), (75, 72), (90, 75), (110, 76),
        (130, 72), (150, 70), (170, 66), (178, 65), (170, 60),
        (160, 55), (155, 50), (142, 45), (140, 40), (135, 35),
        (130, 33), (127, 35), (122, 38), (120, 32), (115, 25),
        (110, 20), (108, 12), (105, 8), (100, 7), (97, 10), (92, 16),
        (88, 22), (85, 19), (80, 13), (77, 8), (75, 15), (72, 20),
        (66, 25), (61, 25), (57, 26), (54, 27), (52, 28), (50, 29),
        (48, 30), (44, 29), (40, 31), (36, 36), (33, 36), (30, 36),
    ],
    "australia": [
        (114, -22), (114, -30), (115, -35), (120, -34), (124, -33),
        (129, -32), (132, -32), (135, -35), (137, -35), (140, -38),
        (142, -39), (145, -38), (147, -39), (150, -37), (150, -34),
        (153, -32), (153, -27), (152, -24), (150, -22), (146, -19),
        (143, -15), (142, -11), (140, -17), (136, -15), (135, -12),
        (132, -12), (130, -13), (126, -14), (122, -17), (118, -20),
    ],
}

# (number, longitude, latitude, place, label)
MARKERS = [
    (1, 4.35, 50.85, "Brussels", "EU summit deadlocks"),
    (2, 56.5, 26.5, "Strait of Hormuz", "Gulf tanker tensions"),
    (3, 30.5, 50.45, "Kyiv", "155 drones overnight"),
    (4, 48.0, 29.4, "Kuwait", "Two Italians killed"),
    (5, -3.7, 40.4, "Madrid", "Spain votes Sunday"),
    (6, 174.8, -41.3, "Wellington", "Hung parliament"),
    (7, 29.5, 1.5, "Eastern DRC", "Ebola tops 12,000"),
    (8, 67.0, 24.9, "Karachi", "Collapse toll rises"),
]

LEADS = [
    ("EUROPE", "EU summit ends in deadlock over Ukraine funds",
     "After more than twelve hours in Brussels, leaders leave with no deal "
     "on the 2028-2034 budget or a \u20ac45bn loan for Ukraine. "
     "A decision waits until December."),
    ("THE GULF", "US stops a second ship as Gulf tensions climb",
     "Washington says it disabled another vessel breaching the US blockade "
     "of Iranian ports, a day after a strike on Saudi Aramco's Jazan "
     "refinery killed one worker. Brent crude nears $98 a barrel."),
    ("UKRAINE", "Russia fires 155 drones in a night of strikes",
     "Air defences down 110 of them, but hits are reported at 27 sites. "
     "Estonia scrambles NATO jets over possible drone activity."),
]

GRID = [
    ("SPAIN", "Spain votes Sunday as conservatives lead the polls",
     "Sanchez makes a final pitch to defy the surveys in a snap election."),
    ("NEW ZEALAND", "Coalition falls one seat short of a majority",
     "Luxon's bloc holds 65 of 130 seats; the Opportunity Party decides."),
    ("KUWAIT", "Two Italians killed in Kuwait drone attack",
     "Technicians servicing air-defence antennas die; Iran denies blame."),
    ("CONGO", "Ebola outbreak passes 12,000 confirmed cases",
     "12,021 infections; responders warn the true toll is higher."),
    ("PAKISTAN", "Karachi collapse toll reaches eight",
     "About 10 people are still missing in the Baloch Colony rubble."),
    ("EGYPT", "Cairo tanker driver arrested over fatal crash",
     "The 21-year-old faces charges after the Ring Road fire killed 31."),
    ("UNITED STATES", "Thanksgiving storm cuts power to 800,000",
     "High winds and flooding hit the East Coast as clean-up begins."),
    ("MARKETS", "Stocks rally as AI-profit fears ease",
     "The S&P 500 gains 1.6% and Shanghai jumps 3.74% in a strong week."),
    ("VENEZUELA", "Caracas to repeal law barring opposition",
     "The move opens the way for barred politicians to stand again."),
    ("TAIWAN", "Local elections test Lai's government",
     "Saturday's vote is a gauge before the 2028 presidential race."),
    ("KENYA", "Cult leader convicted over 123 more deaths",
     "Paul Mackenzie is found guilty in the Malindi starvation case."),
    ("MEXICO", "Mexico complains over a DEA tip line",
     "Mexico City files a formal complaint with Washington."),
    ("ESTONIA", "Estonia to shut every road crossing with Russia",
     "Tallinn acts as NATO jets scramble over drone reports."),
    ("BRAZIL", "Lula names banker Trabuco finance minister",
     "The Bradesco chairman takes the economy portfolio."),
    ("TURKEY", "Erdogan signs Mecca defence pact",
     "The president signs off the deal with Pakistan and Saudi Arabia."),
    ("SOUTH SUDAN", "Kiir lifts emergency in four states",
     "The move comes under three months before the February 2027 vote."),
    ("MYANMAR", "Myanmar rejects ICJ genocide ruling",
     "The military-backed government refuses to carry out the court's orders."),
    ("EUROPE", "Russian sabotage in Europe up 16%",
     "A study counts more incidents in the year to September 2026."),
    ("BRITAIN", "UK warns AI tools speed up hacks",
     "The cyber agency says AI is accelerating attacks."),
    ("GERMANY", "Germany posts 9,000 more jobless",
     "Hiring slows as the labour market cools."),
]

TICKER = [
    "Air Force cloud breached",
    "UN: 16 hunger hotspots",
    "8+ migrants dead, Canaries",
    "380,000 flee Kordofan",
    "Anthropic jumps after IPO",
    "Norse Atlantic halts flights",
    "CPTPP seeks expansion",
    "Duterte denies ICC charges",
    "De Cos named ECB chief",
    "China defence education plan",
]


def project(lon, lat, box):
    """Equirectangular projection into the map box (x, y, w, h)."""
    x, y, w, h = box
    px = x + (lon + 168.0) / 360.0 * w
    py = y + (78.0 - lat) / 134.0 * h
    return px, py


def draw_map(draw, box):
    x, y, w, h = box
    draw.rectangle([x, y, x + w, y + h], fill=SEA, outline=RULE, width=1)
    for pts in CONTINENTS.values():
        xy = [project(lon, lat, box) for lon, lat in pts]
        draw.polygon(xy, fill=LAND)
    for num, lon, lat, _place, _label in MARKERS:
        cx, cy = project(lon, lat, box)
        draw.ellipse([cx - 11, cy - 11, cx + 11, cy + 11],
                     fill=RED, outline=(255, 255, 255), width=2)
        label = str(num)
        tw = draw.textlength(label, font=font(SANS_B, 13))
        draw.text((cx - tw / 2, cy - 9), label,
                  font=font(SANS_B, 13), fill=(255, 255, 255))


def draw_masthead(draw):
    kicker = font(SANS_B, 15)
    title = font(SERIF_B, 46)
    sub = font(SANS, 15)
    draw.text((36, 22), "THE WORLD IN ONE PAGE", font=kicker, fill=RED)
    draw.text((36, 44), "Friday 27 November 2026", font=title, fill=INK)
    right = "33 STORIES  \u00b7  6 CONTINENTS  \u00b7  ONE DAY"
    tw = draw.textlength(right, font=sub)
    draw.text((988 - tw, 30), right, font=sub, fill=SOFT)
    draw.line([(36, 102), (988, 102)], fill=RULE, width=2)
    draw.line([(36, 106), (988, 106)], fill=RULE, width=1)


def draw_leads(draw):
    col_w, gap = 300, 22
    x0, y0 = 36, 122
    tag = font(SANS_B, 14)
    head = font(SERIF_B, 21)
    body = font(SANS, 14)
    for i, (kicker, headline, summary) in enumerate(LEADS):
        x = x0 + i * (col_w + gap)
        draw.text((x, y0), kicker, font=tag, fill=RED)
        y = para(draw, x, y0 + 24, headline, head, col_w, leading=25)
        para(draw, x, y + 4, summary, body, col_w, fill=SOFT, leading=18)
        if i < 2:
            draw.line([(x + col_w + 10, y0), (x + col_w + 10, y0 + 168)],
                      fill=(200, 200, 200), width=1)
    draw.line([(36, 306), (988, 306)], fill=RULE, width=1)


def draw_map_panel(draw):
    box = (36, 322, 640, 176)
    draw_map(draw, box)
    caption = font(SANS_B, 13)
    draw.text((36, 504), "WHERE THE DAY HAPPENED  \u2014  EIGHT PLACES TO WATCH",
              font=caption, fill=INK)
    lx, ly = 700, 322
    title = font(SANS_B, 15)
    draw.text((lx, ly), "ON THE MAP", font=title, fill=RED)
    item = font(SANS, 14)
    bold = font(SANS_B, 14)
    y = ly + 24
    for num, _lon, _lat, place, label in MARKERS:
        draw.ellipse([lx, y + 2, lx + 15, y + 17], fill=RED)
        tw = draw.textlength(str(num), font=font(SANS_B, 11))
        draw.text((lx + 7 - tw / 2, y + 2), str(num),
                  font=font(SANS_B, 11), fill=(255, 255, 255))
        draw.text((lx + 24, y), place, font=bold, fill=INK)
        tw2 = draw.textlength(place, font=bold)
        draw.text((lx + 24 + tw2 + 8, y), "\u2014 " + label,
                  font=item, fill=SOFT)
        y += 22
    draw.line([(36, 528), (988, 528)], fill=RULE, width=1)


def draw_grid(draw):
    col_w, gap = 464, 24
    x0, y0 = 36, 544
    row_h = 41
    tag = font(SANS_B, 12)
    head = font(SERIF_B, 14)
    body = font(SANS, 11)
    for i, (kicker, headline, summary) in enumerate(GRID):
        col, row = i % 2, i // 2
        x = x0 + col * (col_w + gap)
        y = y0 + row * row_h
        draw.text((x, y), kicker, font=tag, fill=RED)
        tw = draw.textlength(kicker, font=tag)
        draw.text((x + tw + 8, y - 1), headline, font=head, fill=INK)
        para(draw, x, y + 17, summary, body, col_w, fill=SOFT, leading=14)
        if col == 0:
            draw.line([(x + col_w + 11, y), (x + col_w + 11, y + 34)],
                      fill=(210, 210, 210), width=1)
    draw.line([(36, 968), (988, 968)], fill=RULE, width=1)


def draw_ticker(draw):
    small = font(SANS_B, 12)
    item = font(SANS, 12)
    draw.text((36, 978), "ALSO TODAY", font=small, fill=RED)
    x = 36 + draw.textlength("ALSO TODAY", font=small) + 12
    para(draw, x, 978, "  \u2022  ".join(TICKER), item, 988 - x,
         fill=SOFT, leading=14)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_leads(draw)
    draw_map_panel(draw)
    draw_grid(draw)
    draw_ticker(draw)
    return img


if __name__ == "__main__":
    build().save("entry.png", optimize=True)
    print("saved entry.png")
