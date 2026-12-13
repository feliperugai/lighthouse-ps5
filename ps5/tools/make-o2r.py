#!/usr/bin/env python3
"""What the port shows of its own, as a small archive (ps5.o2r): the PlayStation button
prompts, the menu's languages (ps5/lang) and its pictures (ps5/art/make-menu-art.py).

    ps5/tools/make-o2r.py OUT.o2r

Banjo-Kazooie names its buttons in words ("PRESS A TO JUMP"); the console build puts a
symbol there (src/port/Patches/ButtonPrompts.cpp in ps5/patches/lighthouse.patch), and this
is where the symbols come from: Kenney's CC0 input prompts (ps5/art/prompts, from
tanuki-billie/kenney-input-prompts), one texture each, 8 times a 16x13 letter of the dialog
font. No game data. The texture layout is from damiantw/PS5_Shipwright's tool of this name,
itself after mshivam019/oot64-ps5's make-playstation-prompts.py. GPL-3.0-or-later.
"""
import io
import struct
import sys
import zipfile
from pathlib import Path
from PIL import Image, ImageDraw

ART = Path(__file__).resolve().parent.parent / "art" / "prompts"
W, H, SCALE = 16, 13, 8     # the letter's cell; ButtonPrompts.cpp has the same
ADVANCE = 14                # how much of the cell's width the symbol has
BITS = 8                    # an IA8 letter's
INK = (34, 26, 22, 255)     # what fills the symbols' holes
DIRECTIONS = ("up", "down", "left", "right")
PROMPTS = {
    "cross": "playstation_button_cross", "circle": "playstation_button_circle",
    "square": "playstation_button_square", "triangle": "playstation_button_triangle",
    "l1": "playstation_trigger_l1", "r1": "playstation_trigger_r1",
    "l2": "playstation_trigger_l2", "r2": "playstation_trigger_r2",
    "l3": "playstation_button_l3", "r3": "playstation_button_r3",
    "options": "playstation5_button_options", "touchpad": "playstation5_touchpad",
    "rstick": "playstation_stick_r",
    **{f"dpad_{d}": f"playstation_dpad_{d}" for d in DIRECTIONS},
    **{f"lstick_{d}": f"playstation_stick_l_{d}" for d in DIRECTIONS},
    **{f"rstick_{d}": f"playstation_stick_r_{d}" for d in DIRECTIONS},
}


def solid(image):
    """Kenney's symbols are cut out: the letters of L2 and R2 are holes, and the scene behind
    showed through them as noise. Ink fills every hole, what no path from the edge reaches."""
    mask = Image.new("L", (image.width + 2, image.height + 2), 0)
    mask.paste(image.getchannel("A").point(lambda a: 255 if a == 255 else 0), (1, 1))
    ImageDraw.floodfill(mask, (0, 0), 128)
    holes = mask.crop((1, 1, image.width + 1, image.height + 1)).point(lambda v: 255 if v == 0 else 0)
    ink = Image.new("RGBA", image.size, INK)
    out = Image.new("RGBA", image.size)
    out.paste(ink, (0, 0), holes)
    out.alpha_composite(image)
    return out


def glyph(name):
    image = solid(Image.open(ART / f"{name}.png").convert("RGBA"))
    image = image.crop(image.getbbox())
    room = (ADVANCE * SCALE - 4, H * SCALE - 8)
    ratio = min(room[0] / image.width, room[1] / image.height)
    image = image.resize((round(image.width * ratio), round(image.height * ratio)), Image.Resampling.LANCZOS)
    out = Image.new("RGBA", (W * SCALE, H * SCALE))
    out.alpha_composite(image, ((ADVANCE * SCALE - image.width) // 2, (H * SCALE - image.height) // 2))
    return out


def resource(image):
    header = bytearray(64)
    struct.pack_into("<BBHIIQ", header, 0, 0, 1, 0, 0x4F544558, 1, 0)  # little-endian, Texture v1
    data = image.tobytes()
    # RGBA32 pixels, loaded as they are (flag 1), for a letter of W x H
    return bytes(header) + struct.pack("<IIIIffI", 1, image.width, image.height, 1,
                                       SCALE * 32 / BITS, SCALE, len(data)) + data


with zipfile.ZipFile(sys.argv[1], "w", zipfile.ZIP_DEFLATED) as out:
    for name, art in PROMPTS.items():
        info = zipfile.ZipInfo(f"ps5/prompts/{name}", (1980, 1, 1, 0, 0, 0))
        out.writestr(info, resource(glyph(art)), zipfile.ZIP_DEFLATED)
    for language in sorted((ART.parents[1] / "lang").glob("*.json")):
        info = zipfile.ZipInfo(f"ps5/lang/{language.name}", (1980, 1, 1, 0, 0, 0))
        out.writestr(info, language.read_bytes(), zipfile.ZIP_DEFLATED)
    for picture in sorted((ART.parent / "menu").glob("*.png")):
        info = zipfile.ZipInfo(f"ps5/menu/{picture.name}", (1980, 1, 1, 0, 0, 0))
        out.writestr(info, picture.read_bytes(), zipfile.ZIP_STORED)
    for name in ("cross", "circle"):    # and as plain pictures, for the menu's buttons
        image = Image.open(ART / f"{PROMPTS[name]}.png").convert("RGBA")
        image = image.crop(image.getbbox()).resize((96, 96), Image.Resampling.LANCZOS)
        png = io.BytesIO()
        image.save(png, "PNG")
        out.writestr(zipfile.ZipInfo(f"ps5/menu/{name}.png", (1980, 1, 1, 0, 0, 0)), png.getvalue())
    for font in sorted((ART.parent / "font").iterdir()):   # Grandstander, SIL OFL 1.1
        info = zipfile.ZipInfo(f"ps5/fonts/{font.name}", (1980, 1, 1, 0, 0, 0))
        out.writestr(info, font.read_bytes(), zipfile.ZIP_DEFLATED)
    out.writestr(zipfile.ZipInfo("ps5/prompts/LICENSE.txt", (1980, 1, 1, 0, 0, 0)), (ART / "LICENSE.txt").read_bytes())
print(f"==> {sys.argv[1]} ({len(PROMPTS)} prompts)")
