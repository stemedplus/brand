#!/usr/bin/env python3
"""Draw the HuMeta icons that have no other source: profile, code, researcher.

Same style as the HuMeta Portal and library catalogue tiles: 192 x 192 PNG, soft green
background with two pale circles, a dark green outline, and red, sage and gold accents.
Run from the repository root: python scripts/humeta_icons.py
"""
from pathlib import Path

from PIL import Image, ImageDraw

S = 4                       # drawn at 4x, then reduced, for smooth edges
SIZE = 192
BG, PALE, WHITE = (232, 240, 232), (220, 233, 220), (255, 255, 255)
GREEN, LINE = (15, 77, 30), (200, 222, 200)
RED, SAGE, GOLD = (166, 52, 36), (98, 150, 106), (227, 188, 79)
OUT = Path(__file__).resolve().parent.parent / "icons" / "humeta"


def canvas():
    im = Image.new("RGB", (SIZE * S, SIZE * S), BG)
    d = ImageDraw.Draw(im)
    d.ellipse(box(130, -30, 230, 70), fill=PALE)      # pale circle, top right
    d.ellipse(box(-30, 140, 40, 210), fill=PALE)      # pale circle, bottom left
    return im, d


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def card(d, x0, y0, x1, y1):
    """A white card with a dark green outline and header bar, like the portal tile."""
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=10 * S, fill=WHITE, outline=GREEN, width=6 * S)
    d.rounded_rectangle(box(x0, y0, x1, y0 + 22), radius=10 * S, fill=GREEN)
    d.rectangle(box(x0, y0 + 12, x1, y0 + 22), fill=GREEN)


def save(im, name):
    OUT.mkdir(parents=True, exist_ok=True)
    im.resize((SIZE, SIZE), Image.LANCZOS).save(OUT / name)


def profile():
    im, d = canvas()
    card(d, 40, 30, 152, 166)
    d.rounded_rectangle(box(54, 38, 96, 46), radius=4 * S, fill=WHITE)
    for y, tag in ((72, RED), (102, SAGE), (132, GOLD)):
        d.rounded_rectangle(box(56, y, 76, y + 14), radius=4 * S, fill=tag)
        d.rounded_rectangle(box(86, y + 3, 136, y + 11), radius=4 * S, fill=LINE)
    save(im, "humeta-profile.png")


def code():
    im, d = canvas()
    card(d, 26, 44, 166, 150)
    for x in (40, 54, 68):
        d.ellipse(box(x - 4, 51, x + 4, 59), fill=WHITE)
    w = 9 * S
    d.line([(78 * S, 78 * S), (56 * S, 100 * S), (78 * S, 122 * S)], fill=RED, width=w, joint="curve")
    d.line([(114 * S, 78 * S), (136 * S, 100 * S), (114 * S, 122 * S)], fill=RED, width=w, joint="curve")
    d.line([(104 * S, 72 * S), (88 * S, 128 * S)], fill=GOLD, width=w)
    for (x, y) in ((78, 78), (56, 100), (78, 122), (114, 78), (136, 100), (114, 122)):
        d.ellipse(box(x - 4.5, y - 4.5, x + 4.5, y + 4.5), fill=RED)
    for (x, y) in ((104, 72), (88, 128)):
        d.ellipse(box(x - 4.5, y - 4.5, x + 4.5, y + 4.5), fill=GOLD)
    save(im, "humeta-code.png")


def researcher():
    im, d = canvas()
    d.ellipse(box(36, 32, 156, 152), fill=WHITE, outline=GREEN, width=6 * S)
    d.ellipse(box(76, 50, 116, 90), fill=RED)
    d.chord(box(54, 98, 138, 182), start=180, end=360, fill=GREEN)
    # keep the shoulders inside the white disc
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).ellipse(box(39, 35, 153, 149), fill=255)
    inner = im.copy()
    im2, d2 = canvas()
    d2.ellipse(box(36, 32, 156, 152), fill=WHITE, outline=GREEN, width=6 * S)
    im2.paste(inner, (0, 0), mask)
    d2 = ImageDraw.Draw(im2)
    d2.ellipse(box(36, 32, 156, 152), outline=GREEN, width=6 * S)
    save(im2, "humeta-researcher.png")


if __name__ == "__main__":
    profile()
    code()
    researcher()
