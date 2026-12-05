"""Draw the front page for Saturday 5 December 2026.

A single 1024x1024 PNG newspaper front page: masthead, two lead stories,
three top stories, forty numbered one-line briefs, a dot-matrix world map
with twelve numbered pins, a day-in-numbers box and a closing markets bar.
Every picture on the page is drawn here in code with Pillow; nothing is
fetched from the network, so the output is fully deterministic.
"""

import math
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "entry.png"

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
RED = (176, 42, 32)
BLUE = (31, 78, 121)
GREY = (110, 108, 100)
LIGHT = (232, 228, 216)
RULE = (180, 175, 160)

FONT_DIR = Path("/usr/share/fonts/truetype/liberation")
SERIF = str(FONT_DIR / "LiberationSerif-Bold.ttf")
SERIF_REG = str(FONT_DIR / "LiberationSerif-Regular.ttf")
SANS = str(FONT_DIR / "LiberationSans-Regular.ttf")
SANS_BOLD = str(FONT_DIR / "LiberationSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to a pixel width; returns a list of lines."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def one_line(draw, text, fnt, width):
    """Shrink text to a single line that fits, adding an ellipsis if cut."""
    if draw.textlength(text, font=fnt) <= width:
        return text
    while text and draw.textlength(text + "\u2026", font=fnt) > width:
        text = text[:-1]
    return text + "\u2026"


def text_lines(draw, text, fnt, width, max_lines=None):
    """Wrap text and cap the number of lines, ellipsis on the last."""
    lines = wrap(draw, text, fnt, width)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = one_line(draw, lines[-1], fnt, width)
    return lines


# ---------------------------------------------------------------- icons
def icon(draw, kind, cx, cy, s, color=INK):
    """Draw a small pictogram centred on (cx, cy), size s, in color."""
    u = s / 10.0  # unit
    x, y = cx, cy
    if kind == "mine":  # crossed pickaxes
        draw.line([(x - 3.6 * u, y - 2.6 * u), (x + 3.6 * u, y + 2.6 * u)],
                  fill=color, width=max(1, int(1.1 * u)))
        draw.line([(x + 3.6 * u, y - 2.6 * u), (x - 3.6 * u, y + 2.6 * u)],
                  fill=color, width=max(1, int(1.1 * u)))
        draw.ellipse([x - 1.1 * u, y - 1.1 * u, x + 1.1 * u, y + 1.1 * u],
                     fill=color)
    elif kind == "gavel":  # judge's gavel
        draw.line([(x - 3.4 * u, y + 3.2 * u), (x + 1.6 * u, y - 1.8 * u)],
                  fill=color, width=max(1, int(1.2 * u)))
        draw.line([(x - 3.8 * u, y - 1.2 * u), (x - 0.6 * u, y - 4.4 * u)],
                  fill=color, width=max(1, int(2.4 * u)))
        draw.line([(x - 4.4 * u, y - 0.6 * u), (x - 1.2 * u, y - 3.8 * u)],
                  fill=color, width=max(1, int(1.0 * u)))
    elif kind == "percent":  # interest-rate sign
        draw.ellipse([x - 3.8 * u, y - 4.2 * u, x - 0.8 * u, y - 1.2 * u],
                     outline=color, width=max(1, int(1.1 * u)))
        draw.ellipse([x + 0.8 * u, y + 1.2 * u, x + 3.8 * u, y + 4.2 * u],
                     outline=color, width=max(1, int(1.1 * u)))
        draw.line([(x - 3.6 * u, y + 3.6 * u), (x + 3.6 * u, y - 3.6 * u)],
                  fill=color, width=max(1, int(1.2 * u)))
    elif kind == "jet":  # fighter jet, nose right
        draw.polygon([(x - 4.2 * u, y + 1.6 * u), (x + 1.2 * u, y - 1.2 * u),
                      (x + 4.4 * u, y), (x + 1.2 * u, y + 1.2 * u),
                      (x - 2.2 * u, y + 3.4 * u), (x - 2.6 * u, y + 1.4 * u)],
                     fill=color)
        draw.polygon([(x - 1.0 * u, y - 1.0 * u), (x - 3.4 * u, y - 3.6 * u),
                      (x - 2.2 * u, y - 0.6 * u)], fill=color)
    elif kind == "flame":
        draw.polygon([(x, y - 4.4 * u), (x + 2.2 * u, y - 0.6 * u),
                      (x + 3.6 * u, y + 1.8 * u), (x + 1.6 * u, y + 4.0 * u),
                      (x - 1.6 * u, y + 4.0 * u), (x - 3.6 * u, y + 1.8 * u),
                      (x - 2.2 * u, y - 0.6 * u)], fill=color)
        draw.ellipse([x - 1.2 * u, y + 0.6 * u, x + 1.2 * u, y + 3.2 * u],
                     fill=PAPER)
    elif kind == "pawn":  # chess pawn
        draw.ellipse([x - 1.6 * u, y - 4.2 * u, x + 1.6 * u, y - 1.0 * u],
                     fill=color)
        draw.polygon([(x - 1.0 * u, y - 1.2 * u), (x + 1.0 * u, y - 1.2 * u),
                      (x + 2.6 * u, y + 2.8 * u), (x - 2.6 * u, y + 2.8 * u)],
                     fill=color)
        draw.rectangle([x - 3.2 * u, y + 2.8 * u, x + 3.2 * u, y + 4.2 * u],
                       fill=color)
    elif kind == "bat":  # cricket bat
        draw.line([(x - 3.2 * u, y + 3.6 * u), (x + 1.4 * u, y - 1.0 * u)],
                  fill=color, width=max(1, int(2.6 * u)))
        draw.line([(x + 1.4 * u, y - 1.0 * u), (x + 3.8 * u, y - 3.4 * u)],
                  fill=color, width=max(1, int(1.2 * u)))
    elif kind == "crown":
        draw.polygon([(x - 3.8 * u, y + 3.0 * u), (x - 3.8 * u, y - 1.6 * u),
                      (x - 1.9 * u, y + 0.6 * u), (x, y - 3.6 * u),
                      (x + 1.9 * u, y + 0.6 * u), (x + 3.8 * u, y - 1.6 * u),
                      (x + 3.8 * u, y + 3.0 * u)], fill=color)
        draw.rectangle([x - 3.8 * u, y + 3.0 * u, x + 3.8 * u, y + 4.2 * u],
                       fill=color)
    elif kind == "chip":  # AI chip
        draw.rectangle([x - 2.6 * u, y - 2.6 * u, x + 2.6 * u, y + 2.6 * u],
                       outline=color, width=max(1, int(1.2 * u)))
        draw.rectangle([x - 1.2 * u, y - 1.2 * u, x + 1.2 * u, y + 1.2 * u],
                       fill=color)
        for d in (-1.4, 0, 1.4):
            draw.line([(x + d * u, y - 4.2 * u), (x + d * u, y - 2.6 * u)],
                      fill=color, width=max(1, int(1.0 * u)))
            draw.line([(x + d * u, y + 2.6 * u), (x + d * u, y + 4.2 * u)],
                      fill=color, width=max(1, int(1.0 * u)))
            draw.line([(x - 4.2 * u, y + d * u), (x - 2.6 * u, y + d * u)],
                      fill=color, width=max(1, int(1.0 * u)))
            draw.line([(x + 2.6 * u, y + d * u), (x + 4.2 * u, y + d * u)],
                      fill=color, width=max(1, int(1.0 * u)))
    elif kind == "scale":  # scales of justice
        draw.line([(x, y - 4.0 * u), (x, y + 4.0 * u)], fill=color,
                  width=max(1, int(1.2 * u)))
        draw.line([(x - 3.4 * u, y - 2.6 * u), (x + 3.4 * u, y - 2.6 * u)],
                  fill=color, width=max(1, int(1.2 * u)))
        draw.polygon([(x - 4.2 * u, y - 0.4 * u), (x - 2.0 * u, y - 0.4 * u),
                      (x - 3.1 * u, y - 2.6 * u)], outline=color)
        draw.polygon([(x + 2.0 * u, y - 0.4 * u), (x + 4.2 * u, y - 0.4 * u),
                      (x + 3.1 * u, y - 2.6 * u)], outline=color)
        draw.rectangle([x - 2.6 * u, y + 4.0 * u, x + 2.6 * u, y + 4.4 * u],
                       fill=color)
    elif kind == "trophy":
        draw.polygon([(x - 2.4 * u, y - 3.6 * u), (x + 2.4 * u, y - 3.6 * u),
                      (x + 1.8 * u, y + 0.4 * u), (x - 1.8 * u, y + 0.4 * u)],
                     fill=color)
        draw.arc([x - 4.0 * u, y - 4.0 * u, x - 1.2 * u, y - 0.4 * u],
                 90, 270, fill=color, width=max(1, int(1.1 * u)))
        draw.arc([x + 1.2 * u, y - 4.0 * u, x + 4.0 * u, y - 0.4 * u],
                 270, 90, fill=color, width=max(1, int(1.1 * u)))
        draw.line([(x, y + 0.4 * u), (x, y + 2.6 * u)], fill=color,
                  width=max(1, int(1.2 * u)))
        draw.rectangle([x - 1.8 * u, y + 2.6 * u, x + 1.8 * u, y + 3.8 * u],
                       fill=color)
    elif kind == "flag":
        draw.line([(x - 2.6 * u, y - 4.2 * u), (x - 2.6 * u, y + 4.2 * u)],
                  fill=color, width=max(1, int(1.2 * u)))
        draw.polygon([(x - 2.6 * u, y - 4.2 * u), (x + 3.8 * u, y - 2.6 * u),
                      (x - 2.6 * u, y - 1.0 * u)], fill=color)
    elif kind == "globe":
        draw.ellipse([x - 4.0 * u, y - 4.0 * u, x + 4.0 * u, y + 4.0 * u],
                     outline=color, width=max(1, int(1.2 * u)))
        draw.ellipse([x - 1.6 * u, y - 4.0 * u, x + 1.6 * u, y + 4.0 * u],
                     outline=color, width=max(1, int(1.0 * u)))
        draw.line([(x - 4.0 * u, y), (x + 4.0 * u, y)], fill=color,
                  width=max(1, int(1.0 * u)))
    elif kind == "rain":  # rain cloud
        draw.ellipse([x - 3.6 * u, y - 3.4 * u, x + 0.4 * u, y + 0.4 * u],
                     fill=color)
        draw.ellipse([x - 0.8 * u, y - 4.2 * u, x + 3.6 * u, y + 0.4 * u],
                     fill=color)
        for dx in (-2.6, 0, 2.6):
            draw.line([(x + dx * u, y + 2.0 * u), (x + dx * u, y + 4.2 * u)],
                      fill=color, width=max(1, int(1.1 * u)))


# ---------------------------------------------------------------- data
LEADS = [
    {
        "kicker": "PAKISTAN  ·  BALOCHISTAN",
        "icon": "mine",
        "headline": "Gunmen storm Barrick mine camp, take hostages",
        "body": ("Militants attacked the camp at Barrick Mining's Reko Diq "
                 "copper-gold project and took several people hostage, "
                 "including foreign nationals, the provincial chief "
                 "minister said. Pakistani security forces launched an "
                 "operation to free them."),
    },
    {
        "kicker": "UNITED STATES  ·  FORT HOOD, TEXAS",
        "icon": "gavel",
        "headline": "Firing squad set for Fort Hood gunman",
        "body": ("The US Army is to execute Nidal Hasan, who killed 13 "
                 "soldiers at Fort Hood in 2009, by firing squad at 1 p.m. "
                 "today — the military's first execution in 65 years — "
                 "after the Supreme Court refused to stop it."),
    },
]

TOP3 = [
    {
        "kicker": "INDIA  ·  ECONOMY",
        "icon": "percent",
        "headline": "India's central bank lifts rate to 6%",
        "body": ("The Reserve Bank raises its repo rate by 50 basis points "
                 "to tame inflation; Sensex and Nifty rally."),
    },
    {
        "kicker": "GULF  ·  US NAVY",
        "icon": "jet",
        "headline": "US F-16 down near Strait of Hormuz",
        "body": ("An American fighter jet goes down near the strait; the "
                 "pilot is rescued, the US Navy says."),
    },
    {
        "kicker": "CHINA  ·  FUJIAN",
        "icon": "flame",
        "headline": "Tunnel truck fire kills 22",
        "body": ("A truck catches fire inside a tunnel in Fujian province; "
                 "22 people die and four more are taken to hospital."),
    },
]

BRIEFS = [
    ("CHESS", "Gukesh and Sindarov draw Game 9; Sindarov keeps his lead."),
    ("CRICKET", "South Africa beat Bangladesh by 123 runs in the 2nd ODI."),
    ("BRITAIN", "King Charles III and tech leaders unveil principles on the risks of AI."),
    ("IRAN", "Iran's president says Tehran is ready for dialogue with the United States."),
    ("TECH", "Tesla's Full Self-Driving launches in China as Level 2 driver assistance."),
    ("AI RACE", "Trump says the US leads the AI race as TSMC pledges another $100bn."),
    ("TECH", "Reviews find Anthropic and OpenAI labs vulnerable to cyberattacks."),
    ("JAPAN", "The US military sets new off-base rules after the Okinawa murder case."),
    ("SNOOKER", "Judd Trump beats O'Sullivan 6-4 to reach the UK semis."),
    ("AUSTRALIA", "The south-east faces high bushfire danger on day two of a heatwave."),
    ("INDIA", "A Botswana-born cheetah gives birth to four cubs at Kuno National Park."),
    ("INDIA", "Gagan Narang takes over as Indian Olympic Association president."),
    ("BRITAIN", "Russell Brand appeals his rape and sexual-assault conviction."),
    ("AFRICA", "The UN seeks $2.8bn to fight hunger and famine risk in the Horn of Africa."),
    ("ASIA", "The Asian Development Bank approves $350m for education in Bangladesh."),
    ("TRADE", "India and the US continue trade talks in New Delhi."),
    ("INDIA", "Four tigers, a tigress and two cubs among them, found dead in Maharashtra."),
    ("INDIA", "President Murmu presents the National Disability Awards in New Delhi."),
    ("INDIA", "DRDO gets a new chairman: Dr Jagannath Nayak."),
    ("INDIA", "IIM Indore releases the CAT 2026 provisional answer key."),
    ("INDIA", "Kerala passes a tough campus ragging law: up to two years in jail."),
    ("INDIA", "India launches Exam Prep Karo, free crash courses for JEE aspirants."),
    ("BUSINESS", "Walmart names Rohit Bhagat as Flipkart CEO from February 2027."),
    ("GAZA", "Winter rains flood displacement camps across the Gaza Strip."),
    ("SYRIA", "Damascus says it will not pay Assad-era debts to Russia and Iran."),
    ("HONG KONG", "Joshua Wong appeals against his ten-year sentence."),
    ("BANGLADESH", "Sheikh Hasina says she plans to return home in early December."),
    ("SOUTH AFRICA", "Purple fences spread in a campaign against disability stigma."),
    ("AUSTRALIA", "Police swarm Perth's Hyde Park after a car is driven into a lake."),
    ("AUSTRALIA", "Australia launches a $5m water-safety program."),
    ("AVIATION", "SIA and Malaysia Airlines to let flyers switch to earlier flights from 2027."),
    ("PHILIPPINES", "Manila suspends number coding for Tuesday's feast day."),
    ("CANADA", "A fog advisory is in effect for Toronto and parts of the GTA."),
    ("INDIA", "Raj Thackeray granted bail in a 2008 protest case."),
    ("CHINA", "China plans smaller classes in a big shift for education."),
    ("WORLD", "World Soil Day is marked around the globe."),
    ("CRICKET", "Syed Mushtaq Ali Trophy final set: Baroda to face Andhra."),
    ("CRICKET", "Women's Big Bash final: Sydney Sixers meet Perth Scorchers."),
    ("CRICKET", "Desert Vipers beat Sharjah Warriorz by 14 runs in the ILT20."),
    ("GOLF", "Tiger Woods continues to struggle on his return at the Hero World Challenge."),
]

# (number, label, latitude, longitude)
PINS = [
    (1, "Reko Diq, Pakistan", 29.0, 62.0),
    (2, "Fort Hood, Texas", 31.1, -97.8),
    (3, "New Delhi, India", 28.6, 77.2),
    (4, "Strait of Hormuz", 26.5, 56.5),
    (5, "Fujian, China", 26.0, 118.0),
    (6, "Geneva, Switzerland", 46.2, 6.1),
    (7, "Gqeberha, S. Africa", -34.0, 25.6),
    (8, "London, Britain", 51.5, -0.1),
    (9, "Gaza", 31.5, 34.5),
    (10, "Dhaka, Bangladesh", 23.8, 90.4),
    (11, "Toronto, Canada", 43.7, -79.4),
    (12, "Sydney, Australia", -33.9, 151.2),
]

NUMBERS = [
    ("22", "killed in the Fujian tunnel fire"),
    ("50bp", "RBI rate rise, to 6%"),
    ("6-4", "Trump over O'Sullivan at the UK Championship"),
    ("4", "cheetah cubs born at Kuno"),
    ("123", "runs: South Africa's ODI win over Bangladesh"),
]


# ---------------------------------------------------------------- map
# Continents approximated by overlapping ellipses in map coordinates.
# Each tuple: (centre x, centre y, radius x, radius y).
LAND = [
    (150, 528, 95, 26),   # North America
    (95, 522, 30, 12),    # Alaska
    (212, 562, 26, 10),   # Central America
    (228, 502, 18, 8),    # Greenland
    (255, 600, 38, 30),   # South America
    (430, 518, 36, 15),   # Europe
    (440, 575, 42, 35),   # Africa
    (540, 522, 88, 28),   # Asia
    (520, 558, 20, 18),   # India
    (585, 562, 22, 10),   # South-East Asia
    (600, 603, 32, 14),   # Australia
    (395, 545, 14, 10),   # Arabia
]


def draw_map(draw, x0, y0, w, h):
    """Dot-matrix world map with numbered pins, inside (x0, y0, w, h)."""
    draw.rectangle([x0, y0, x0 + w, y0 + h], outline=RULE, width=1)
    step = 7
    for gx in range(x0 + 4, x0 + w - 3, step):
        for gy in range(y0 + 4, y0 + h - 3, step):
            for (cx, cy, rx, ry) in LAND:
                if ((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2 <= 1.0:
                    draw.ellipse([gx - 2, gy - 2, gx + 2, gy + 2],
                                 fill=BLUE)
                    break
    for (num, label, lat, lon) in PINS:
        px = x0 + (lon + 180.0) / 360.0 * w
        py = y0 + (75.0 - lat) / 130.0 * h
        draw.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED,
                     outline=PAPER, width=1)
        fnt = font(SANS_BOLD, 10)
        tw = draw.textlength(str(num), font=fnt)
        draw.text((px - tw / 2, py - 5), str(num), font=fnt, fill=(255, 255, 255))
    return


# ---------------------------------------------------------------- page
def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 28  # margin
    inner = W - 2 * m

    # Masthead
    title_f = font(SERIF, 52)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 18), title, font=title_f, fill=INK)
    d.line([(m, 84), (W - m, 84)], fill=INK, width=3)
    d.line([(m, 89), (W - m, 89)], fill=INK, width=1)
    date_f = font(SANS_BOLD, 17)
    dateline = "SATURDAY 5 DECEMBER 2026  ·  45 STORIES FROM SIX CONTINENTS"
    tw = d.textlength(dateline, font=date_f)
    d.text(((W - tw) / 2, 96), dateline, font=date_f, fill=RED)
    sub_f = font(SERIF_REG, 14)
    sub = "The day's news, summed up in one picture"
    tw = d.textlength(sub, font=sub_f)
    d.text(((W - tw) / 2, 118), sub, font=sub_f, fill=GREY)

    # Lead stories
    y = 146
    col_w = (inner - 24) // 2
    for i, lead in enumerate(LEADS):
        x = m + i * (col_w + 24)
        icon(d, lead["icon"], x + 26, y + 26, 44, RED)
        k_f = font(SANS_BOLD, 13)
        d.text((x + 56, y + 8), lead["kicker"], font=k_f, fill=RED)
        h_f = font(SERIF, 25)
        lines = text_lines(d, lead["headline"], h_f, col_w, max_lines=2)
        yy = y + 34
        for line in lines:
            d.text((x, yy), line, font=h_f, fill=INK)
            yy += 29
        b_f = font(SANS, 14)
        lines = text_lines(d, lead["body"], b_f, col_w, max_lines=5)
        yy += 2
        for line in lines:
            d.text((x, yy), line, font=b_f, fill=INK)
            yy += 18
    d.line([(m, 330), (W - m, 330)], fill=RULE, width=1)

    # Top three stories
    y = 342
    col3 = (inner - 48) // 3
    for i, story in enumerate(TOP3):
        x = m + i * (col3 + 24)
        icon(d, story["icon"], x + 22, y + 18, 36, BLUE)
        k_f = font(SANS_BOLD, 12)
        d.text((x + 46, y + 8), story["kicker"], font=k_f, fill=BLUE)
        h_f = font(SERIF, 19)
        lines = text_lines(d, story["headline"], h_f, col3, max_lines=2)
        yy = y + 46
        for line in lines:
            d.text((x, yy), line, font=h_f, fill=INK)
            yy += 22
        b_f = font(SANS, 13)
        lines = text_lines(d, story["body"], b_f, col3, max_lines=2)
        yy += 1
        for line in lines:
            d.text((x, yy), line, font=b_f, fill=INK)
            yy += 16
    d.line([(m, 470), (W - m, 470)], fill=RULE, width=1)

    # Map + numbers
    my = 482
    map_w = 640
    map_h = 158
    draw_map(d, m, my, map_w, map_h)
    nx = m + map_w + 16
    nw = W - m - nx
    d.rectangle([nx, my, nx + nw, my + map_h], outline=RULE, width=1)
    t_f = font(SANS_BOLD, 13)
    d.text((nx + 12, my + 8), "THE DAY IN NUMBERS", font=t_f, fill=RED)
    yy = my + 30
    n_f = font(SERIF, 20)
    l_f = font(SANS, 12)
    for (num, label) in NUMBERS:
        d.text((nx + 12, yy), num, font=n_f, fill=INK)
        tw = d.textlength(num, font=n_f)
        lab = one_line(d, label, l_f, nw - tw - 28)
        d.text((nx + 18 + tw, yy + 5), lab, font=l_f, fill=GREY)
        yy += 25
    d.line([(m, 652), (W - m, 652)], fill=RULE, width=1)

    # Briefs, two columns of twenty
    y = 662
    col_w = (inner - 24) // 2
    b_f = font(SANS, 12)
    k_f = font(SANS_BOLD, 12)
    for i, (tag, text) in enumerate(BRIEFS):
        col = i // 20
        row = i % 20
        x = m + col * (col_w + 24)
        yy = y + row * 15
        num = f"{i + 6:>2}. "
        d.text((x, yy), num, font=k_f, fill=RED)
        nw_ = d.textlength(num, font=k_f)
        d.text((x + nw_, yy), tag, font=k_f, fill=BLUE)
        tw = d.textlength(tag, font=k_f)
        body = f" {text}"
        body = one_line(d, body, b_f, col_w - nw_ - tw - 2)
        d.text((x + nw_ + tw, yy), body, font=b_f, fill=INK)

    # Footer markets bar
    fy = 972
    d.rectangle([m, fy, W - m, fy + 34], fill=LIGHT, outline=RULE, width=1)
    f_f = font(SANS_BOLD, 13)
    f2_f = font(SANS, 13)
    d.text((m + 10, fy + 10), "MARKETS", font=f_f, fill=RED)
    msg = ("Sensex & Nifty rally after the RBI hike  ·  US markets closed "
           "for the weekend  ·  World Soil Day")
    d.text((m + 92, fy + 10), msg, font=f2_f, fill=INK)

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    draw_page()
