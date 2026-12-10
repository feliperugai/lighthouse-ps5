#!/usr/bin/env python3
# Lighthouse for the PlayStation 5 - the title's art: a lighthouse at night, drawn here.
#
#   python3 ps5/art/make-title-art.py      ps5/sce_sys/icon0.png, pic0.dds and pic1.dds
#
# Original drawing: nothing from the game. Needs Pillow and numpy.
# SPDX-License-Identifier: MIT
import subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ps5 = Path(__file__).resolve().parent.parent
out = ps5 / "sce_sys"


def draw(w, h, cx, scale):
    t = np.linspace(0, 1, h)[:, None]
    top, low = np.array([12, 18, 48]), np.array([236, 132, 84])
    sky = top + (low - top) * (t ** 1.7)
    img = Image.fromarray(np.repeat(sky[:, None, :], w, 1).astype(np.uint8)).convert("RGBA")
    rng = np.random.default_rng(64)
    d = ImageDraw.Draw(img)
    for _ in range(int(w * h / 16000)):
        x, y = rng.integers(w), int(rng.random() ** 1.5 * h * .55)
        r = rng.random() * scale * .006
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 250, 230, 255))
    s = lambda v: v * scale
    base, lamp = h * .80, h * .80 - s(.56)
    # the beam
    beam = Image.new("RGBA", img.size)
    b = ImageDraw.Draw(beam)
    for side in (-1, 1):
        b.polygon([(cx, lamp), (cx + side * w * 1.2, lamp - s(.34)), (cx + side * w * 1.2, lamp + s(.10))], fill=(255, 230, 150, 105))
    b.ellipse((cx - s(.16), lamp - s(.16), cx + s(.16), lamp + s(.16)), fill=(255, 236, 170, 190))
    img.alpha_composite(beam.filter(ImageFilter.GaussianBlur(s(.025))))
    d = ImageDraw.Draw(img)
    # the sea and the rock
    d.rectangle((0, base + s(.03), w, h), fill=(20, 48, 82))
    for i in range(6):
        y = base + s(.06 + .035 * i)
        for x0 in range(-int(s(.2)), w, int(s(.22))):
            x = x0 + (i % 2) * s(.11)
            d.arc((x, y, x + s(.11), y + s(.03)), 180, 360, fill=(58, 104, 142), width=max(2, int(s(.006))))
    d.polygon([(cx - s(.40), base + s(.07)), (cx - s(.25), base - s(.02)), (cx - s(.1), base - s(.05)), (cx + s(.14), base - s(.05)), (cx + s(.28), base), (cx + s(.42), base + s(.07))], fill=(38, 34, 48))
    # the tower, in red and white bands
    y0, y1, w0, w1 = lamp + s(.06), base - s(.04), s(.055), s(.10)
    for i in range(6):
        a, z = i / 6, (i + 1) / 6
        ya, yz = y0 + (y1 - y0) * a, y0 + (y1 - y0) * z
        wa, wz = w0 + (w1 - w0) * a, w0 + (w1 - w0) * z
        d.polygon([(cx - wa, ya), (cx + wa, ya), (cx + wz, yz), (cx - wz, yz)], fill=(206, 58, 52) if i % 2 else (246, 240, 226))
    d.rectangle((cx - s(.085), y0 - s(.018), cx + s(.085), y0), fill=(34, 32, 44))
    d.rectangle((cx - s(.042), lamp - s(.04), cx + s(.042), y0 - s(.018)), fill=(255, 232, 140))
    for x in (-.042, 0, .042):
        d.line((cx + s(x), lamp - s(.04), cx + s(x), y0 - s(.018)), fill=(34, 32, 44), width=max(2, int(s(.008))))
    d.polygon([(cx - s(.066), lamp - s(.04)), (cx + s(.066), lamp - s(.04)), (cx, lamp - s(.12))], fill=(206, 58, 52))
    return img.convert("RGB")


draw(1024, 1024, 512, 1024).resize((512, 512), Image.LANCZOS).save(out / "icon0.png")
with tempfile.TemporaryDirectory() as tmp:
    pic = Path(tmp) / "pic.png"
    draw(3840, 2160, 2750, 2160).save(pic)
    subprocess.check_call([sys.executable, str(ps5 / "tools/png-to-title-dds.py"), str(pic), str(out / "pic0.dds")])
(out / "pic1.dds").write_bytes((out / "pic0.dds").read_bytes())
