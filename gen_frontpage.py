#!/usr/bin/env python3
"""Front page for Saturday 5 December 2026 (1024x1024 PNG).

news-image-20261205: THE WORLD TODAY, a newspaper front page summing up
the day's world news. The hero story is the end of the siege at the Reko
Diq copper-and-gold camp in Balochistan; twenty further stories sit in five
regional groups, with a ticker of briefs and the day in numbers.

The page is drawn with Pillow from fixed data only: no randomness, no
clock, no network. Running the generator twice writes identical bytes.
The hero photograph (hero-reko-diq.webp) was made in the agent session
that built this entry and lives in this repository.
"""
from PIL import Image, ImageDraw, ImageFont, ImageOps

PAGE_W, PAGE_H = 1024, 1024
MARGIN = 16

PAPER = (246, 241, 231)
INK = (25, 25, 25)
RED = (163, 22, 33)
NAVY = (18, 53, 91)
WHITE = (255, 255, 255)
MUTED = (90, 84, 74)
GOLD = (246, 196, 66)
PALE = (214, 222, 232)
FRAME = (180, 172, 156)
DETAIL = (70, 64, 54)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

HERO_PHOTO = "media-generation-hero-reko-diq-0-1665bc2f-b91a-4ce9-a783-8ac9ec50686d.webp"


def load_font(path, size):
    return ImageFont.truetype(path, size)


def fit_lines(draw, text, fnt, width):
    """Split text into lines that fit width, breaking on word boundaries."""
    out = []
    current = ""
    for word in text.split():
        candidate = (current + " " + word).strip()
        if not current or draw.textlength(candidate, font=fnt) <= width:
            current = candidate
        else:
            out.append(current)
            current = word
    if current:
        out.append(current)
    return out


def write_block(draw, lines, x, y, fnt, fill, leading):
    """Draw lines top to bottom; return the y below the last line."""
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ------------------------------------------------------------------ content
HERO = {
    "kicker": "BALOCHISTAN  •  PAKISTAN",
    "headline": "SIEGE ENDS AT REKO DIQ: 8 HOSTAGES DEAD, 1,000 FREED",
    "standfirst": (
        "Militants stormed the Reko Diq copper-and-gold camp, took about two "
        "dozen workers hostage and killed eight. Army commandos killed all "
        "seven gunmen and evacuated more than 1,000 employees. (AP, BBC)"
    ),
    "caption": "RESCUE HELICOPTERS AT REKO DIQ, BALOCHISTAN",
}

SECTIONS = [
    ("MIDDLE EAST", (140, 47, 57), [
        ("F-16 DOWN NEAR HORMUZ", "US jet crashes; pilot rescued."),
        ("TANKERS HIT OFF UAE", "Iran claims five hit; UKMTO counts 3-4."),
        ("MISSILE OVER RIYADH", "Saudi stops Houthi missile."),
        ("GAZA FORCE IN 60 DAYS", "500 peacekeepers to deploy."),
    ]),
    ("EUROPE", (31, 78, 121), [
        ("12 KILLED IN UKRAINE", "Strikes hit Kyiv; Kaniv dam damaged."),
        ("BLAST AT SAROV", "Five dead at nuclear centre; no radiation."),
        ("1.6M RUSSIAN LOSSES", "MI6: casualties top 1.6 million."),
        ("BELGIUM TALKS CALLED", "Coalition talks Monday; AfD eyes premier."),
    ]),
    ("AMERICAS", (0, 110, 110), [
        ("FORT HOOD EXECUTION", "First US military execution in 65 years."),
        ("WALTZ IS PRESS SECRETARY", "Starts 1 January, Trump names him."),
        ("LEAFLETS OVER HAVANA", "Plane drops calls for elections."),
        ("FAA GROUND STOP", "Rare stop disrupts US flights."),
    ]),
    ("ASIA-PACIFIC", (46, 110, 46), [
        ("TUNNEL FIRE KILLS 26", "Bus trapped in Fujian tunnel blaze."),
        ("TIANWEN-2 SAMPLES ROCK", "China samples asteroid Kamo'oalewa."),
        ("SATELLITE WEAPON TEST", "China fired a weapon at a missile."),
        ("AIRLINES INK FARE PACT", "SIA, Malaysia Airlines agree fares."),
    ]),
    ("TECH & MARKETS", (102, 51, 122), [
        ("STOCKS SLIDE", "Dow ~50,761; Nvidia delays 10-Q."),
        ("AI HACKS HIT AGENCIES", "China-linked tool hit CIA, FBI, USDA."),
        ("EXXON EYES VENEZUELA", "Exxon inspects China-stake oil project."),
        ("BINANCE HEIST $6.3B", "Exchange details a $6.3B heist."),
    ]),
]

DAY_NUMBERS = [
    ("26", "dead in the Fujian tunnel fire"),
    ("8", "hostages killed at Reko Diq"),
    ("12", "killed in Russian strikes on Ukraine"),
    ("1.6M", "Russian casualties since 2022 (MI6)"),
    ("12,500", "Ebola cases in Africa"),
    ("50,761", "Dow close (-0.8%)"),
]

TICKER_TEXT = (
    "ALSO TODAY — Gambia votes; Touray the first woman candidate  •  "
    "50 killed in Nigeria  •  23 migrants drown off Tunisia  •  "
    "Ebola passes 12,500  •  Ralph Siegel dies at 81  •  "
    "WEF offers chair to Lagarde"
)

FOOTER_TEXT = (
    "Sources: Reuters, AP, BBC, Al Jazeera, AFP, NYT, Xinhua, CNSA, UKMTO, IAEA — "
    "all stories from Saturday 5 December 2026."
)


# ------------------------------------------------------------------ drawing
def draw_masthead(draw):
    title = load_font(SERIF_BOLD, 62)
    draw.text((MARGIN, 8), "THE WORLD TODAY", font=title, fill=INK)
    dateline = load_font(SANS_BOLD, 20)
    draw.text((MARGIN, 84), "SATURDAY  •  5 DECEMBER 2026",
              font=dateline, fill=RED)
    motto = "ONE DAY  •  ONE PICTURE"
    draw.text((PAGE_W - MARGIN - draw.textlength(motto, font=dateline), 84),
              motto, font=dateline, fill=INK)
    draw.rectangle([MARGIN, 114, PAGE_W - MARGIN, 118], fill=RED)
    draw.rectangle([MARGIN, 121, PAGE_W - MARGIN, 122], fill=INK)


def draw_hero(canvas, draw):
    x, y, w, h = MARGIN, 130, PAGE_W - 2 * MARGIN, 312
    draw.rectangle([x, y, x + w, y + h], fill=NAVY)
    photo = Image.open(HERO_PHOTO).convert("RGB")
    photo = ImageOps.fit(photo, (400, h - 28), method=Image.LANCZOS)
    canvas.paste(photo, (x + 14, y + 14))
    bar_top = y + 14 + (h - 28) - 24
    draw.rectangle([x + 14, bar_top, x + 14 + 400, y + 14 + (h - 28)],
                   fill=(20, 20, 20))
    caption = load_font(SANS_BOLD, 12)
    draw.text((x + 24, bar_top + 4), HERO["caption"], font=caption, fill=WHITE)
    tx, tw = x + 434, w - 434 - 18
    cy = y + 22
    kicker = load_font(SANS_BOLD, 17)
    draw.text((tx, cy), HERO["kicker"], font=kicker, fill=GOLD)
    cy += 30
    headline = load_font(SANS_BOLD, 39)
    cy = write_block(draw, fit_lines(draw, HERO["headline"], headline, tw),
                     tx, cy, headline, WHITE, 46)
    cy += 12
    standfirst = load_font(SANS, 19)
    write_block(draw, fit_lines(draw, HERO["standfirst"], standfirst, tw),
                tx, cy, standfirst, PALE, 25)


def draw_section(draw, title, colour, stories, bx, by, bw, bh):
    draw.rectangle([bx, by, bx + bw, by + bh], outline=FRAME, width=1)
    draw.rectangle([bx, by, bx + bw, by + 32], fill=colour)
    heading = load_font(SANS_BOLD, 19)
    draw.text((bx + 10, by + 6), title, font=heading, fill=WHITE)
    lead_font = load_font(SANS_BOLD, 15)
    detail_font = load_font(SANS, 14)
    step = (bh - 42) / len(stories)
    slot_y = by + 42
    for lead, detail in stories:
        y = slot_y
        y = write_block(draw, fit_lines(draw, lead, lead_font, bw - 20)[:2],
                        bx + 10, y, lead_font, INK, 18)
        y = write_block(draw, fit_lines(draw, detail, detail_font, bw - 20)[:1],
                        bx + 10, y, detail_font, DETAIL, 17)
        slot_y += step


def draw_numbers(draw, bx, by, bw, bh):
    draw.rectangle([bx, by, bx + bw, by + bh], outline=FRAME, width=1)
    draw.rectangle([bx, by, bx + bw, by + 32], fill=DETAIL)
    heading = load_font(SANS_BOLD, 19)
    draw.text((bx + 10, by + 6), "THE DAY IN NUMBERS", font=heading, fill=WHITE)
    value_font = load_font(SANS_BOLD, 20)
    label_font = load_font(SANS, 13)
    row_y = by + 40
    for value, label in DAY_NUMBERS:
        draw.text((bx + 12, row_y), value, font=value_font, fill=RED)
        label_x = bx + 12 + draw.textlength(value, font=value_font) + 8
        draw.text((label_x, row_y + 3), label, font=label_font, fill=INK)
        row_y += 32


def draw_ticker_and_footer(draw):
    top = 452 + 2 * 240 + 8 + 10
    draw.rectangle([MARGIN, top, PAGE_W - MARGIN, top + 46], fill=INK)
    ticker_font = load_font(SANS_BOLD, 15)
    lines = fit_lines(draw, TICKER_TEXT, ticker_font, PAGE_W - 2 * MARGIN - 20)
    write_block(draw, lines[:2], MARGIN + 10, top + 6, ticker_font, WHITE, 18)
    footer_font = load_font(SANS, 13)
    write_block(draw, fit_lines(draw, FOOTER_TEXT, footer_font,
                                PAGE_W - 2 * MARGIN),
                MARGIN, top + 54, footer_font, MUTED, 17)


def build_page():
    canvas = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    draw = ImageDraw.Draw(canvas)
    draw_masthead(draw)
    draw_hero(canvas, draw)
    cell_w, cell_h = 320, 240
    origin_x, origin_y = MARGIN, 452
    slots = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1)]
    for (title, colour, stories), (col, row) in zip(SECTIONS, slots):
        draw_section(draw, title, colour, stories,
                     origin_x + col * (cell_w + 16),
                     origin_y + row * (cell_h + 8),
                     cell_w, cell_h)
    draw_numbers(draw,
                 origin_x + 2 * (cell_w + 16),
                 origin_y + 1 * (cell_h + 8),
                 cell_w, cell_h)
    draw_ticker_and_footer(draw)
    return canvas


def main():
    page = build_page()
    page.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", page.size)


if __name__ == "__main__":
    main()
