#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

Fresh generator for news-image-20261205: a newspaper front page with one
hero story (the Reko Diq siege) and twenty more stories in five region
groups, plus a ticker of briefs and the day in numbers. Deterministic: no
randomness, no timestamps, fixed strings only, so repeated runs write
identical bytes. The hero photograph was generated in-session and is stored
in this repository as hero-reko-diq.webp.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H = 1024, 1024
PAPER = (246, 241, 231)
INK = (25, 25, 25)
RED = (163, 22, 33)
NAVY = (18, 53, 91)
WHITE = (255, 255, 255)
MUTED = (90, 84, 74)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

HERO_IMG = "media-generation-hero-reko-diq-0-1665bc2f-b91a-4ce9-a783-8ac9ec50686d.webp"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, lh):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


# ---------------------------------------------------------------- stories
HERO_KICKER = "BALOCHISTAN  •  PAKISTAN"
HERO_HEAD = "SIEGE ENDS AT REKO DIQ: 8 HOSTAGES DEAD, 1,000 FREED"
HERO_STAND = (
    "Militants stormed the Reko Diq copper-and-gold camp, took about two "
    "dozen workers hostage and killed eight. Army commandos killed all "
    "seven gunmen and evacuated more than 1,000 employees. (AP, BBC)"
)

GROUPS = [
    ("MIDDLE EAST", (140, 47, 57), [
        ("F-16 DOWN NEAR HORMUZ",
         "US jet crashes; pilot rescued."),
        ("TANKERS HIT OFF UAE",
         "Iran claims five hit; UKMTO counts 3-4."),
        ("MISSILE OVER RIYADH",
         "Saudi stops Houthi missile."),
        ("GAZA FORCE IN 60 DAYS",
         "500 peacekeepers to deploy."),
    ]),
    ("EUROPE", (31, 78, 121), [
        ("12 KILLED IN UKRAINE",
         "Strikes hit Kyiv; Kaniv dam damaged."),
        ("BLAST AT SAROV",
         "Five dead at nuclear centre; no radiation."),
        ("1.6M RUSSIAN LOSSES",
         "MI6: casualties top 1.6 million."),
        ("BELGIUM TALKS CALLED",
         "Coalition talks Monday; AfD eyes premier."),
    ]),
    ("AMERICAS", (0, 110, 110), [
        ("FORT HOOD EXECUTION",
         "First US military execution in 65 years."),
        ("WALTZ IS PRESS SECRETARY",
         "Starts 1 January, Trump names him."),
        ("LEAFLETS OVER HAVANA",
         "Plane drops calls for elections."),
        ("FAA GROUND STOP",
         "Rare stop disrupts US flights."),
    ]),
    ("ASIA-PACIFIC", (46, 110, 46), [
        ("TUNNEL FIRE KILLS 26",
         "Bus trapped in Fujian tunnel blaze."),
        ("TIANWEN-2 SAMPLES ROCK",
         "China samples asteroid Kamo'oalewa."),
        ("SATELLITE WEAPON TEST",
         "China fired a weapon at a missile."),
        ("AIRLINES INK FARE PACT",
         "SIA, Malaysia Airlines agree fares."),
    ]),
    ("TECH & MARKETS", (102, 51, 122), [
        ("STOCKS SLIDE",
         "Dow ~50,761; Nvidia delays 10-Q."),
        ("AI HACKS HIT AGENCIES",
         "China-linked tool hit CIA, FBI, USDA."),
        ("EXXON EYES VENEZUELA",
         "Exxon inspects China-stake oil project."),
        ("BINANCE HEIST $6.3B",
         "Exchange details a $6.3B heist."),
    ]),
]

NUMBERS = [
    ("26", "dead in the Fujian tunnel fire"),
    ("8", "hostages killed at Reko Diq"),
    ("12", "killed in Russian strikes on Ukraine"),
    ("1.6M", "Russian casualties since 2022 (MI6)"),
    ("12,500", "Ebola cases in Africa"),
    ("50,761", "Dow close (-0.8%)"),
]

TICKER = (
    "ALSO TODAY — Gambia votes; Touray the first woman candidate  •  "
    "50 killed in Nigeria  •  23 migrants drown off Tunisia  •  "
    "Ebola passes 12,500  •  Ralph Siegel dies at 81  •  "
    "WEF offers chair to Lagarde"
)

FOOTER = (
    "Sources: Reuters, AP, BBC, Al Jazeera, AFP, NYT, Xinhua, CNSA, UKMTO, IAEA — "
    "all stories from Saturday 5 December 2026."
)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 16  # page margin

    # ---- masthead
    f_mast = font(SERIF_B, 62)
    d.text((mx, 8), "THE WORLD TODAY", font=f_mast, fill=INK)
    f_date = font(SANS_B, 20)
    d.text((mx, 84), "SATURDAY  •  5 DECEMBER 2026", font=f_date, fill=RED)
    d.text((W - mx - d.textlength("ONE DAY  •  ONE PICTURE", font=f_date), 84),
           "ONE DAY  •  ONE PICTURE", font=f_date, fill=INK)
    d.rectangle([mx, 114, W - mx, 118], fill=RED)
    d.rectangle([mx, 121, W - mx, 122], fill=INK)

    # ---- hero panel
    hx, hy, hw, hh = mx, 130, W - 2 * mx, 312
    d.rectangle([hx, hy, hx + hw, hy + hh], fill=NAVY)
    hero = Image.open(HERO_IMG).convert("RGB")
    hero = ImageOps.fit(hero, (400, hh - 28), method=Image.LANCZOS)
    img.paste(hero, (hx + 14, hy + 14))
    # caption bar over the photo's foot
    cap_y = hy + 14 + (hh - 28) - 24
    d.rectangle([hx + 14, cap_y, hx + 14 + 400, hy + 14 + (hh - 28)],
                fill=(20, 20, 20))
    d.text((hx + 24, cap_y + 4), "RESCUE HELICOPTERS AT REKO DIQ, BALOCHISTAN",
           font=font(SANS_B, 12), fill=WHITE)
    tx = hx + 434
    tw = hw - 434 - 18
    y = hy + 22
    f_kick = font(SANS_B, 17)
    d.text((tx, y), HERO_KICKER, font=f_kick, fill=(246, 196, 66))
    y += 30
    f_head = font(SANS_B, 39)
    y = draw_lines(d, wrap(d, HERO_HEAD, f_head, tw), tx, y, f_head, WHITE, 46)
    y += 12
    f_stand = font(SANS, 19)
    y = draw_lines(d, wrap(d, HERO_STAND, f_stand, tw), tx, y, f_stand,
                   (214, 222, 232), 25)

    # ---- region groups: 3 columns x 2 rows (5 groups; last cell = numbers)
    col_w, row_h = 320, 240
    gx0, gy0 = mx, 452
    positions = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1)]
    f_sec = font(SANS_B, 19)
    f_lead = font(SANS_B, 15)
    f_det = font(SANS, 14)
    for (title, color, items), (cx, cy) in zip(GROUPS, positions):
        bx = gx0 + cx * (col_w + 16)
        by = gy0 + cy * (row_h + 8)
        d.rectangle([bx, by, bx + col_w, by + row_h], outline=(180, 172, 156), width=1)
        d.rectangle([bx, by, bx + col_w, by + 32], fill=color)
        d.text((bx + 10, by + 6), title, font=f_sec, fill=WHITE)
        iy = by + 42
        slot = (row_h - 42) / len(items)
        for lead, det in items:
            ly = iy
            lead_lines = wrap(d, lead, f_lead, col_w - 20)[:2]
            ly = draw_lines(d, lead_lines, bx + 10, ly, f_lead, INK, 18)
            det_lines = wrap(d, det, f_det, col_w - 20)[:1]
            ly = draw_lines(d, det_lines, bx + 10, ly, f_det, (70, 64, 54), 17)
            iy += slot
    # sixth cell: the day in numbers
    bx = gx0 + 2 * (col_w + 16)
    by = gy0 + 1 * (row_h + 8)
    d.rectangle([bx, by, bx + col_w, by + row_h], outline=(180, 172, 156), width=1)
    d.rectangle([bx, by, bx + col_w, by + 32], fill=(70, 64, 54))
    d.text((bx + 10, by + 6), "THE DAY IN NUMBERS", font=f_sec, fill=WHITE)
    f_num = font(SANS_B, 20)
    f_numlab = font(SANS, 13)
    sy = by + 40
    for val, lab in NUMBERS:
        d.text((bx + 12, sy), val, font=f_num, fill=RED)
        vx = bx + 12 + d.textlength(val, font=f_num) + 8
        d.text((vx, sy + 3), lab, font=f_numlab, fill=INK)
        sy += 32

    # ---- ticker + footer
    ty = gy0 + 2 * row_h + 8 + 10
    d.rectangle([mx, ty, W - mx, ty + 46], fill=INK)
    f_tick = font(SANS_B, 15)
    tick_lines = wrap(d, TICKER, f_tick, W - 2 * mx - 20)
    draw_lines(d, tick_lines[:2], mx + 10, ty + 6, f_tick, WHITE, 18)
    f_foot = font(SANS, 13)
    fy = ty + 54
    draw_lines(d, wrap(d, FOOTER, f_foot, W - 2 * mx), mx, fy, f_foot, MUTED, 17)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
