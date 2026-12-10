#!/usr/bin/env python3
"""The menu's pictures, drawn from nothing (no game art): the wooden boards it is written on
and the honey that runs down from its top (src/port/UI/MenuSkin.cpp). GPL-3.0-or-later.

    ps5/art/make-menu-art.py        writes ps5/art/menu/{wood,honey}.png
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

OUT = Path(__file__).resolve().parent / "menu"
rng = np.random.default_rng(1998)


def noise(w, h, cells_x, cells_y):
    """Smooth noise from -1 to 1."""
    grid = rng.uniform(-1, 1, (cells_y, cells_x)).astype(np.float32)
    return np.asarray(Image.fromarray(grid).resize((w, h), Image.Resampling.BICUBIC))


def wood(w=1600, h=900, boards=9):
    out = np.zeros((h, w, 3), np.float32)
    dark, light = np.array([44, 23, 10], np.float32), np.array([96, 54, 24], np.float32)
    edges = np.linspace(0, h, boards + 1).round().astype(int)
    for top, bottom in zip(edges, edges[1:]):
        bh = bottom - top
        yy, xx = np.mgrid[0:bh, 0:w].astype(np.float32)
        # the grain: lines along the board that bend around a knot or two
        bend = noise(w, bh, 9, 3) * 10
        for _ in range(rng.integers(0, 3)):
            kx, ky = rng.uniform(0, w), rng.uniform(.25, .75) * bh
            d2 = ((xx - kx) / 70) ** 2 + ((yy - ky) / 22) ** 2
            bend += np.sign(yy - ky + 1e-3) * 16 * np.exp(-d2)
        lines = np.sin((yy + bend) * .55 + noise(w, bh, 12, 4) * 2.2)
        tone = .42 + .13 * lines + .10 * noise(w, bh, 14, 24) + .06 * noise(w, bh, 160, bh // 2)
        tone += rng.uniform(-.07, .07)
        tone = np.round(tone * 14) / 14 * .6 + tone * .4      # a little painted
        # lit from above: a bright upper edge, a shaded lower one, then the gap
        tone += .30 * np.exp(-yy / 3) - .30 * np.exp(-(bh - 1 - yy) / 6)
        tone[-3:] = -.25
        board = dark + (light - dark) * np.clip(tone, -.3, 1.2)[..., None]
        out[top:bottom] = board
    image = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
    # darker towards the edges
    yy, xx = np.mgrid[-1:1:h * 1j, -1:1:w * 1j]
    shade = 1 - .34 * np.clip(np.maximum(np.abs(xx) ** 5, np.abs(yy) ** 4), 0, 1)
    return Image.fromarray((np.asarray(image) * shade[..., None]).astype(np.uint8)).convert("RGBA")


def honey(w=2048, band=160, drop=96):
    """The band (the upper part, behind the tabs) and what runs down from it."""
    s = 2
    W, H = w * s, (band + drop) * s
    x = np.arange(W, dtype=np.float32) / s
    reach = np.full(W, 6., np.float32) + 3 * np.sin(x / 61) + 2 * np.sin(x / 23 + 1)
    at = 20.
    while at < w:
        half, length = rng.uniform(11, 26), rng.choice([rng.uniform(12, 34), rng.uniform(44, 84)], p=[.65, .35])
        reach = np.maximum(reach, (6 + length) / (1 + (np.abs(x - at) / half) ** 4))
        at += rng.uniform(44, 120)
    reach = np.convolve(np.pad(reach, 8, "edge"), np.ones(17) / 17, "valid")
    yy = np.arange(H, dtype=np.float32)[:, None] / s
    mask = (yy < band + reach[None, :]).astype(np.float32)
    solid = Image.fromarray((mask * 255).astype(np.uint8))
    inner = np.asarray(solid.filter(ImageFilter.GaussianBlur(7 * s)), np.float32) / 255
    t = np.clip(yy / (band + drop), 0, 1)
    stops = [(0., (255, 214, 92)), (.45, (250, 178, 40)), (.75, (236, 146, 18)), (1., (206, 104, 8))]
    rgb = np.stack([np.interp(t[:, 0], [a for a, _ in stops], [c[i] for _, c in stops]) for i in range(3)], 1)
    rgb = np.repeat(rgb[:, None, :], W, 1)
    rim = np.clip((.86 - inner) / .36, 0, 1)[..., None]       # darker close to the border
    rgb = rgb * (1 - rim * .55) + np.array([120, 52, 4]) * rim * .55
    # a shine on the left of every drip, and one along the top
    left = np.roll(inner, 5 * s, 1) - np.roll(inner, -5 * s, 1)
    shine = np.clip(-left * 1.5 - .12, 0, 1) * np.clip((yy - band + 8) / 20, 0, 1) * mask
    shine = np.asarray(Image.fromarray((shine * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2 * s)), np.float32) / 255
    top = np.exp(-((yy - 16) / 7) ** 2) * .5
    lit = np.clip(shine + top, 0, 1)[..., None]
    rgb = rgb * (1 - lit) + np.array([255, 246, 205]) * lit
    # the outline, and a shadow on the wood
    outline = np.asarray(solid.filter(ImageFilter.MaxFilter(2 * 3 + 1)), np.float32) / 255
    shadow = np.asarray(solid.filter(ImageFilter.GaussianBlur(5 * s)), np.float32) / 255
    shadow = np.roll(shadow, 6 * s, 0) * .55
    shadow[:6 * s] = .55
    edge = np.array([84, 36, 4])
    color = rgb * mask[..., None] + edge * (1 - mask[..., None]) * outline[..., None]
    alpha = np.maximum(outline, shadow)
    color = np.where((outline > 0)[..., None], color, np.array([18, 8, 2]))
    rgba = np.dstack([color, alpha * 255]).clip(0, 255).astype(np.uint8)
    return Image.fromarray(rgba).resize((w, band + drop), Image.Resampling.LANCZOS)


OUT.mkdir(exist_ok=True)
wood().save(OUT / "wood.png", optimize=True)
honey().save(OUT / "honey.png", optimize=True)
