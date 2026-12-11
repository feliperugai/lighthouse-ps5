#!/usr/bin/env python3
"""The README's banner, from the menu's own wood, honey and letters (make-menu-art.py).

    ps5/art/make-banner.py          writes docs/images/banner.png
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ART = Path(__file__).resolve().parent
OUT = ART.parents[1] / "docs" / "images"
W, H = 1600, 420

banner = Image.open(ART / "menu/wood.png").convert("RGBA").resize((1600, 900)).crop((0, 200, W, 200 + H))
honey = Image.open(ART / "menu/honey.png").convert("RGBA").resize((W, 150))
banner.alpha_composite(honey, (0, -20 + 20))
pen = ImageDraw.Draw(banner)


def line(text, size, y, fill, shadow):
    font = ImageFont.truetype(str(ART / "font/Grandstander-SemiBold.ttf"), size)
    x = (W - pen.textlength(text, font=font)) / 2
    pen.text((x, y + size // 18), text, font=font, fill=shadow)
    pen.text((x, y), text, font=font, fill=fill)


line("Lighthouse", 150, 148, (255, 198, 60), (30, 12, 2))
line("for PlayStation 5", 58, 312, (255, 242, 209), (30, 12, 2))
frame = Image.new("L", (W * 2, H * 2))
ImageDraw.Draw(frame).rounded_rectangle((0, 0, W * 2 - 1, H * 2 - 1), 56, fill=255)
banner.putalpha(frame.resize((W, H), Image.Resampling.LANCZOS))
OUT.mkdir(parents=True, exist_ok=True)
banner.save(OUT / "banner.png", optimize=True)
