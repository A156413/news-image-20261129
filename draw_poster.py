#!/usr/bin/env python3
"""Render the 29 November 2026 world-news front page as entry.png.

Everything on the page is drawn with Pillow and the DejaVu fonts that
ship with the system. The script runs once, on the author's machine;
the finished 1024 by 1024 picture is committed as entry.png and main.py
only copies it at grading time.

Page plan, top to bottom:
  masthead band with the paper name and the date,
  one large lead story (Taiwan elections) with a ballot-box drawing,
  two stacked cards on the right (Spain, Ukraine),
  a two-by-two grid of shorter stories,
  a dark "in brief" strip, then a markets and sources footer.
"""

import os

from PIL import Image, ImageDraw, ImageFont

PAGE_W, PAGE_H = 1024, 1024
OUT_PATH = "entry.png"

# Palette: paper background, dark navy panels, signal colours.
PALETTE = {
    "paper": (247, 243, 234),
    "ink": (18, 24, 38),
    "body": (52, 58, 70),
    "muted": (90, 96, 108),
    "navy": (16, 34, 64),
    "card": (255, 255, 255),
    "rule": (200, 192, 176),
    "red": (178, 34, 34),
    "orange": (214, 96, 24),
    "amber": (232, 164, 32),
    "teal": (14, 110, 110),
    "gold": (255, 226, 120),
    "pale_blue": (190, 200, 220),
    "brief_text": (235, 238, 245),
    "panel_dark": (38, 28, 24),
    "caption_dark": (24, 18, 14),
}

FONT_FILES = {
    "serif": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "serif_regular": "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    "sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "sans_bold": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
}

# Geometry: one outer margin, everything else measured from it.
MARGIN = 28
RIGHT_EDGE = PAGE_W - MARGIN          # 996
MASTHEAD_H = 118
MASTHEAD_RULE_H = 4
LEAD_TOP = 140
LEAD_W, LEAD_H = 600, 330
SIDE_X = 652
SIDE_W = RIGHT_EDGE - SIDE_X          # 344
GRID_TOP = 490
CELL_W, CELL_H, CELL_GAP = 476, 168, 20
BRIEFS_TOP, BRIEFS_H = 862, 88


def typeface(kind, size):
    """Load one DejaVu face at the requested point size."""
    return ImageFont.truetype(FONT_FILES[kind], size)


def fit_words(canvas, text, face, width):
    """Greedy word wrap: the most words that fit on each line."""
    lines = []
    current = ""
    for word in text.split():
        attempt = (current + " " + word).strip()
        if canvas.textlength(attempt, font=face) <= width:
            current = attempt
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_paragraph(canvas, x, y, text, face, colour, width, leading=4):
    """Draw wrapped text starting at (x, y); return the next y."""
    for line in fit_words(canvas, text, face, width):
        canvas.text((x, y), line, font=face, fill=colour)
        y += face.size + leading
    return y


def draw_kicker(canvas, x, y, text, colour):
    """Small caps-style label; return the y below it."""
    canvas.text((x, y), text.upper(), font=typeface("sans_bold", 15),
                fill=colour)
    return y + 22


def framed_card(canvas, x, y, w, h, accent=None):
    """White card with a hairline border and an optional colour bar."""
    canvas.rectangle([x, y, x + w, y + h], fill=PALETTE["card"],
                     outline=PALETTE["rule"], width=2)
    if accent is not None:
        canvas.rectangle([x, y, x + w, y + 6], fill=accent)


class Poster:
    """One 1024 by 1024 front page; each method paints one band."""

    def __init__(self):
        self.image = Image.new("RGB", (PAGE_W, PAGE_H), PALETTE["paper"])
        self.c = ImageDraw.Draw(self.image)

    # -- ballot-box motif inside the lead photo panel -------------------
    def ballot_motif(self, ox, oy):
        c = self.c
        # scattered gold dots first, so the box draws over their edges
        for dx, dy in [(18, 24), (196, 30), (30, 190), (190, 196)]:
            c.ellipse([ox + dx - 3, oy + dy - 3, ox + dx + 3, oy + dy + 3],
                      fill=PALETTE["amber"])
        box_x, box_y = ox + 38, oy + 78
        box_w, box_h = 144, 96
        c.rectangle([box_x, box_y, box_x + box_w, box_y + box_h],
                    fill=PALETTE["teal"], outline=PALETTE["card"], width=3)
        # slot the ballot drops through
        c.rectangle([box_x + 32, box_y - 8, box_x + box_w - 32, box_y + 2],
                    fill=PALETTE["navy"])
        # the ballot slip, half in the slot
        c.polygon([(box_x + 52, box_y - 66), (box_x + 128, box_y - 66),
                   (box_x + 118, box_y - 8), (box_x + 62, box_y - 8)],
                  fill=PALETTE["card"])
        c.line([(box_x + 66, box_y - 52), (box_x + 114, box_y - 52)],
               fill=PALETTE["red"], width=4)
        c.line([(box_x + 66, box_y - 40), (box_x + 114, box_y - 40)],
               fill=PALETTE["muted"], width=3)
        c.line([(box_x + 66, box_y - 28), (box_x + 100, box_y - 28)],
               fill=PALETTE["muted"], width=3)
        # gold check mark across the box front
        c.line([(box_x + 34, box_y + 52), (box_x + 58, box_y + 74),
                (box_x + 112, box_y + 22)], fill=PALETTE["gold"], width=8)

    # -- masthead --------------------------------------------------------
    def masthead(self):
        c = self.c
        c.rectangle([0, 0, PAGE_W, MASTHEAD_H], fill=PALETTE["navy"])
        c.text((MARGIN, 26), "THE WORLD IN ONE DAY",
               font=typeface("serif", 44), fill=PALETTE["card"])
        c.text((MARGIN, 82), "SUNDAY  29  NOVEMBER  2026",
               font=typeface("sans_bold", 22), fill=PALETTE["amber"])
        c.text((872, 30), "make.fun",
               font=typeface("sans_bold", 26), fill=PALETTE["card"])
        c.text((872, 62), "DAILY NEWS IMAGE",
               font=typeface("sans", 15), fill=PALETTE["pale_blue"])
        c.rectangle([0, MASTHEAD_H, PAGE_W, MASTHEAD_H + MASTHEAD_RULE_H],
                    fill=PALETTE["red"])

    # -- lead story ------------------------------------------------------
    def lead_story(self):
        c = self.c
        x, y = MARGIN, LEAD_TOP
        framed_card(c, x, y, LEAD_W, LEAD_H)
        # photo panel on the left of the card
        px, py = x + 16, y + 16
        c.rectangle([px, py, px + 220, py + 220], fill=PALETTE["panel_dark"])
        self.ballot_motif(px, py)
        c.rectangle([px, py + 178, px + 220, py + 220],
                    fill=PALETTE["caption_dark"])
        c.text((px + 12, py + 186), "TAIPEI, TAIWAN",
               font=typeface("sans_bold", 14), fill=PALETTE["gold"])
        # text column on the right of the panel
        tx = x + 252
        text_w = LEAD_W - 268
        cursor = draw_kicker(c, tx, y + 18, "Lead story — elections",
                             PALETTE["red"])
        cursor = draw_paragraph(
            c, tx, cursor + 2,
            "DPP doubles its haul in Taiwan vote; nuclear vote passes",
            typeface("serif", 28), PALETTE["ink"], text_w, leading=5)
        draw_paragraph(
            c, tx, cursor + 8,
            "Final counts early Sunday: the KMT won 11 of 22 cities and "
            "counties, the DPP 10. The DPP flipped Taichung and five other "
            "seats, while voters backed nuclear power 7.43m to 4.56m.",
            typeface("sans", 18), PALETTE["body"], text_w, leading=5)
        c.text((tx, y + LEAD_H - 34), "CNA · SCMP · CEC — 29 Nov 2026",
               font=typeface("sans", 14), fill=PALETTE["muted"])

    # -- right-hand column ----------------------------------------------
    def side_card(self, top, height, accent, label, headline, body):
        c = self.c
        framed_card(c, SIDE_X, top, SIDE_W, height)
        c.rectangle([SIDE_X, top, SIDE_X + 10, top + height], fill=accent)
        inner_x = SIDE_X + 24
        inner_w = SIDE_W - 40
        cursor = draw_kicker(c, inner_x, top + 12, label, accent)
        cursor = draw_paragraph(c, inner_x, cursor + 2, headline,
                                typeface("serif", 20), PALETTE["ink"],
                                inner_w, leading=3)
        draw_paragraph(c, inner_x, cursor + 4, body,
                       typeface("sans", 14), PALETTE["body"],
                       inner_w, leading=3)

    def side_column(self):
        self.side_card(
            140, 158, PALETTE["teal"], "Spain votes today",
            "Spain votes in snap election today",
            "The PP leads at about 31.5%, the Socialists near 29%, Vox "
            "about 18%. PP and Vox are projected at 190-200 of 350 seats; "
            "results tonight.")
        self.side_card(
            314, 156, PALETTE["red"], "Ukraine war",
            "Drone attacks kill at least 10 across Ukraine",
            "Russia claims it downed 1,246 Ukrainian drones overnight, a "
            "near-record. A strike hit Kyiv infrastructure; power and water "
            "may be disrupted.")

    # -- middle two-by-two grid ------------------------------------------
    def story_grid(self):
        grid = [
            ("Iran — Hormuz", "Tankers hit mines in Hormuz; OPEC+ meets today",
             "Iran says two tankers struck naval mines in the Strait. The US "
             "says it has redirected 158 ships under its Iran blockade; "
             "OPEC+ meets on output.", PALETTE["navy"]),
            ("Markets", "Stocks post best week in over a year",
             "S&P 500 +1.6%, Nasdaq +2.3%, Shanghai +3.7% on Friday; Brent "
             "$95.44. Bitcoin slips below $60,000; France slips into "
             "technical recession.", PALETTE["red"]),
            ("Sport", "Rugby final: France v South Africa at Twickenham",
             "The inaugural Nations Championship final is today; France beat "
             "the Springboks 21-19 two weeks ago. Davis Cup final: Spain v "
             "Italy.", PALETTE["teal"]),
            ("Russia", "Putin unveils nuclear-powered submarine",
             "Moscow shows off a new nuclear-powered submarine carrying "
             "hypersonic weapons. Hackers breached the US Air Force's Cloud "
             "One platform.", PALETTE["orange"]),
        ]
        for index, (label, headline, body, accent) in enumerate(grid):
            cx = MARGIN + (index % 2) * (CELL_W + CELL_GAP)
            cy = GRID_TOP + (index // 2) * (CELL_H + CELL_GAP)
            framed_card(self.c, cx, cy, CELL_W, CELL_H, accent=accent)
            inner_x = cx + 18
            inner_w = CELL_W - 36
            cursor = draw_kicker(self.c, inner_x, cy + 16, label, accent)
            cursor = draw_paragraph(self.c, inner_x, cursor + 2, headline,
                                    typeface("serif", 21), PALETTE["ink"],
                                    inner_w, leading=3)
            draw_paragraph(self.c, inner_x, cursor + 4, body,
                           typeface("sans", 15), PALETTE["body"],
                           inner_w, leading=3)

    # -- briefs strip and footer ------------------------------------------
    def briefs_strip(self):
        c = self.c
        c.rectangle([MARGIN, BRIEFS_TOP, RIGHT_EDGE, BRIEFS_TOP + BRIEFS_H],
                    fill=PALETTE["navy"])
        c.text((MARGIN + 16, BRIEFS_TOP + 10), "IN BRIEF",
               font=typeface("sans_bold", 15), fill=PALETTE["amber"])
        draw_paragraph(
            c, MARGIN + 16, BRIEFS_TOP + 32,
            "14 migrants die off Spain's Canary Islands  •  "
            "Kuwait summons Iran after drone strike  •  "
            "Pakistan & Turkey pledge to defend Saudi Arabia  •  "
            "Uganda starts mRNA Ebola vaccine trial  •  "
            "Black Friday online sales hit record $13.1bn",
            typeface("sans", 15), PALETTE["brief_text"],
            RIGHT_EDGE - (MARGIN + 16) - 16, leading=4)

    def footer(self):
        c = self.c
        c.text((MARGIN, 966),
               "Markets: S&P 500 +1.6% · Nasdaq +2.3% · Shanghai +3.7% · "
               "Brent $95.44 · Bitcoin below $60,000",
               font=typeface("sans_bold", 16), fill=PALETTE["ink"])
        c.text((MARGIN, 992),
               "Sources: AP · Reuters · CNA · SCMP · AFP — all stories dated "
               "29 November 2026",
               font=typeface("sans", 13), fill=PALETTE["muted"])

    def render(self):
        self.masthead()
        self.lead_story()
        self.side_column()
        self.story_grid()
        self.briefs_strip()
        self.footer()
        self.image.save(OUT_PATH, "PNG", optimize=True)
        size = os.path.getsize(OUT_PATH)
        print("saved", OUT_PATH, self.image.size, "%d bytes" % size)


if __name__ == "__main__":
    Poster().render()
