"""Compose the entry image: 27 November 2026 world news in one picture.

A generated hero photograph fills the square. Over it this program
draws a navy masthead with the date and a navy panel with the day's
five biggest stories, numbered, plus a two-line ticker of smaller
ones. All copy lives in the tables below. Offline and deterministic:
the same hero always produces the same /output/entry.png.
"""
import glob
import os
from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
PANEL_TOP = 556
BAR_BOTTOM = 106

NAVY = (13, 32, 50)
CREAM = (243, 233, 205)
RED = (196, 50, 39)
GOLD = (216, 166, 66)
PALE = (206, 211, 206)
DIM = (178, 188, 184)

STORIES = [
    ("STORM BATTERS US EAST COAST",
     "Thanksgiving storm cuts power to 724,000, cancels 400 flights"),
    ("DRONE STRIKE KILLS ITALIANS IN KUWAIT",
     "Two technicians dead at an air-defense site; Iran denies blame"),
    ("EU SUMMIT ENDS IN DEADLOCK",
     "Leaders fail to agree the budget and a $49B loan for Ukraine"),
    ("EBOLA CASES PASS 12,000 IN CONGO",
     "Nearly 6,000 dead as fighting hampers the containment effort"),
    ("ECB PICKS ITS NEXT CHIEF",
     "Spain's Hernandez de Cos chosen to succeed Lagarde in Frankfurt"),
]

TICKER = [
    "Zelenskyy warns of an imminent major Russian strike on the power grid",
    "New Zealand PM loses majority  |  Argentina bars money-printing for state",
]


def font(name, size):
    path = "/usr/share/fonts/truetype/dejavu/" + name
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def masthead(draw):
    draw.rectangle([0, 0, SIZE, BAR_BOTTOM], fill=NAVY)
    draw.rectangle([0, BAR_BOTTOM, SIZE, BAR_BOTTOM + 6], fill=RED)
    draw.text((32, 15), "THE WORLD IN ONE PICTURE",
              font=font("DejaVuSerif-Bold.ttf", 44), fill=CREAM)
    draw.text((32, 67), "FRIDAY 27 NOVEMBER 2026",
              font=font("DejaVuSans-Bold.ttf", 26), fill=GOLD)


def story(draw, number, title, summary, top):
    draw.ellipse([28, top + 2, 72, top + 46], fill=RED)
    draw.text((50, top + 7), str(number),
              font=font("DejaVuSans-Bold.ttf", 28), fill=CREAM, anchor="ma")
    draw.text((88, top), title,
              font=font("DejaVuSans-Bold.ttf", 27), fill=CREAM)
    draw.text((88, top + 34), summary,
              font=font("DejaVuSans.ttf", 21), fill=PALE)


def panel(draw):
    draw.rectangle([0, PANEL_TOP, SIZE, SIZE], fill=NAVY + (233,))
    draw.rectangle([0, PANEL_TOP, SIZE, PANEL_TOP + 6], fill=RED + (255,))
    top = PANEL_TOP + 22
    for number, (title, summary) in enumerate(STORIES, start=1):
        story(draw, number, title, summary, top)
        top += 74
    for row, line in enumerate(TICKER):
        draw.text((32, 960 + 24 * row), line,
                  font=font("DejaVuSans.ttf", 16), fill=DIM)


def find_hero(here):
    matches = sorted(glob.glob(os.path.join(here, "media-generation-hero-*.png")))
    if not matches:
        raise FileNotFoundError("no media-generation-hero-*.png next to build.py")
    return matches[0]


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    hero = Image.open(find_hero(here)).convert("RGB")
    poster = hero.resize((SIZE, SIZE), Image.LANCZOS)
    draw = ImageDraw.Draw(poster, "RGBA")
    masthead(draw)
    panel(draw)
    os.makedirs("/output", exist_ok=True)
    poster.save("/output/entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
