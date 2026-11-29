#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news front page (1024x1024 PNG).

Layout: masthead band, one big lead story (Taiwan elections) with a
drawn ballot-box motif, two right-hand cards, a 2x2 middle grid, a briefs
strip and a markets/sources footer. All drawing is local with Pillow;
the committed entry.png is what main.py ships, never drawn at runtime.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

INK = (18, 24, 38)
PAPER = (247, 243, 234)
NAVY = (16, 34, 64)
RED = (178, 34, 34)
ORANGE = (214, 96, 24)
AMBER = (232, 164, 32)
TEAL = (14, 110, 110)
GREY = (90, 96, 108)
LINE = (200, 192, 176)
CARD = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, color, max_w, leading=4):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += fnt.size + leading
    return y


def kicker(draw, x, y, text, color=RED):
    f = font(SANS_B, 15)
    draw.text((x, y), text.upper(), font=f, fill=color)
    return y + 22


def ballot_box(draw, px, py, pw, ph):
    """Draw a ballot box with a ballot slip on a dark panel."""
    # box body
    bx, by, bw, bh = px + 38, py + 78, 144, 96
    draw.rectangle([bx, by, bx + bw, by + bh], fill=TEAL, outline=(255, 255, 255), width=3)
    # slot
    draw.rectangle([bx + 32, by - 8, bx + bw - 32, by + 2], fill=(16, 34, 64))
    # ballot slip going into the slot
    draw.polygon([(bx + 52, by - 66), (bx + 128, by - 66), (bx + 118, by - 8),
                  (bx + 62, by - 8)], fill=(255, 255, 255))
    draw.line([(bx + 66, by - 52), (bx + 114, by - 52)], fill=RED, width=4)
    draw.line([(bx + 66, by - 40), (bx + 114, by - 40)], fill=GREY, width=3)
    draw.line([(bx + 66, by - 28), (bx + 100, by - 28)], fill=GREY, width=3)
    # check mark on the box
    draw.line([(bx + 34, by + 52), (bx + 58, by + 74), (bx + 112, by + 22)],
              fill=(255, 226, 120), width=8)
    # small stars / dots
    for (sx, sy) in [(px + 18, py + 24), (px + 196, py + 30), (px + 30, py + 190),
                     (px + 190, py + 196)]:
        draw.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=AMBER)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((28, 26), "THE WORLD IN ONE DAY", font=font(SERIF, 44), fill=(255, 255, 255))
    d.text((28, 82), "SUNDAY  29  NOVEMBER  2026", font=font(SANS_B, 22), fill=AMBER)
    d.text((872, 30), "make.fun", font=font(SANS_B, 26), fill=(255, 255, 255))
    d.text((872, 62), "DAILY NEWS IMAGE", font=font(SANS, 15), fill=(190, 200, 220))
    d.rectangle([0, 118, W, 122], fill=RED)

    # ---- lead story (left, big): Taiwan elections ----
    lx, ly, lw, lh = 28, 140, 600, 330
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=CARD, outline=LINE, width=2)
    px, py, pw, ph = lx + 16, ly + 16, 220, 220
    d.rectangle([px, py, px + pw, py + ph], fill=(38, 28, 24))
    ballot_box(d, px, py, pw, ph)
    d.rectangle([px, py + 178, px + pw, py + ph], fill=(24, 18, 14))
    d.text((px + 12, py + 186), "TAIPEI, TAIWAN", font=font(SANS_B, 14), fill=(255, 226, 120))
    tx = lx + 252
    y = ly + 18
    y = kicker(d, tx, y, "Lead story — elections")
    y = para(d, tx, y + 2, "DPP doubles its haul in Taiwan vote; nuclear vote passes",
             font(SERIF, 28), INK, lw - 268, leading=5)
    y = para(d, tx, y + 8,
             "Final counts early Sunday: the KMT won 11 of 22 cities and counties, "
             "the DPP 10. The DPP flipped Taichung and five other seats, while "
             "voters backed nuclear power 7.43m to 4.56m.",
             font(SANS, 18), (52, 58, 70), lw - 268, leading=5)
    d.text((tx, ly + lh - 34), "CNA · SCMP · CEC — 29 Nov 2026",
           font=font(SANS, 14), fill=GREY)

    # ---- right column: two cards ----
    rx, rw = 652, 344
    # Spain
    ry, rh = 140, 158
    d.rectangle([rx, ry, rx + rw, ry + rh], fill=CARD, outline=LINE, width=2)
    d.rectangle([rx, ry, rx + 10, ry + rh], fill=TEAL)
    y = ry + 12
    y = kicker(d, rx + 24, y, "Spain votes today", color=TEAL)
    y = para(d, rx + 24, y + 2, "Spain votes in snap election today",
             font(SERIF, 20), INK, rw - 40, leading=3)
    para(d, rx + 24, y + 4,
         "The PP leads at about 31.5%, the Socialists near 29%, Vox about 18%. "
         "PP and Vox are projected at 190-200 of 350 seats; results tonight.",
         font(SANS, 14), (52, 58, 70), rw - 40, leading=3)
    # Ukraine
    ry2, rh2 = 314, 156
    d.rectangle([rx, ry2, rx + rw, ry2 + rh2], fill=CARD, outline=LINE, width=2)
    d.rectangle([rx, ry2, rx + 10, ry2 + rh2], fill=RED)
    y = ry2 + 12
    y = kicker(d, rx + 24, y, "Ukraine war")
    y = para(d, rx + 24, y + 2, "Drone attacks kill at least 10 across Ukraine",
             font(SERIF, 20), INK, rw - 40, leading=3)
    para(d, rx + 24, y + 4,
         "Russia claims it downed 1,246 Ukrainian drones overnight, a near-record. "
         "A strike hit Kyiv infrastructure; power and water may be disrupted.",
         font(SANS, 14), (52, 58, 70), rw - 40, leading=3)
    # ---- middle 2x2 grid ----
    gy, gh, gw, gap = 490, 168, 476, 20
    cards = [
        ("Iran — Hormuz", "Tankers hit mines in Hormuz; OPEC+ meets today",
         "Iran says two tankers struck naval mines in the Strait. The US says it "
         "has redirected 158 ships under its Iran blockade; OPEC+ meets on output.", NAVY),
        ("Markets", "Stocks post best week in over a year",
         "S&P 500 +1.6%, Nasdaq +2.3%, Shanghai +3.7% on Friday; Brent $95.44. "
         "Bitcoin slips below $60,000; France slips into technical recession.", RED),
        ("Sport", "Rugby final: France v South Africa at Twickenham",
         "The inaugural Nations Championship final is today; France beat the "
         "Springboks 21-19 two weeks ago. Davis Cup final: Spain v Italy.", TEAL),
        ("Russia", "Putin unveils nuclear-powered submarine",
         "Moscow shows off a new nuclear-powered submarine carrying hypersonic "
         "weapons. Hackers breached the US Air Force's Cloud One platform.", ORANGE),
    ]
    for i, (kick, head, body, col) in enumerate(cards):
        cx = 28 + (i % 2) * (gw + gap)
        cy = gy + (i // 2) * (gh + gap)
        d.rectangle([cx, cy, cx + gw, cy + gh], fill=CARD, outline=LINE, width=2)
        d.rectangle([cx, cy, cx + gw, cy + 6], fill=col)
        y = cy + 16
        y = kicker(d, cx + 18, y, kick, color=col)
        y = para(d, cx + 18, y + 2, head, font(SERIF, 21), INK, gw - 36, leading=3)
        para(d, cx + 18, y + 4, body, font(SANS, 15), (52, 58, 70), gw - 36, leading=3)

    # ---- briefs strip ----
    by, bh = 862, 88
    d.rectangle([28, by, 996, by + bh], fill=NAVY)
    d.text((44, by + 10), "IN BRIEF", font=font(SANS_B, 15), fill=AMBER)
    briefs = ("14 migrants die off Spain's Canary Islands  •  "
              "Kuwait summons Iran after drone strike  •  "
              "Pakistan & Turkey pledge to defend Saudi Arabia  •  "
              "Uganda starts mRNA Ebola vaccine trial  •  "
              "Black Friday online sales hit record $13.1bn")
    para(d, 44, by + 32, briefs, font(SANS, 15), (235, 238, 245), 936, leading=4)

    # ---- footer ----
    d.text((28, 966), "Markets: S&P 500 +1.6% · Nasdaq +2.3% · Shanghai +3.7% · Brent $95.44 · Bitcoin below $60,000",
           font=font(SANS_B, 16), fill=INK)
    d.text((28, 992), "Sources: AP · Reuters · CNA · SCMP · AFP — all stories dated 29 November 2026",
           font=font(SANS, 13), fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    print("saved", OUT, img.size)


if __name__ == "__main__":
    main()
