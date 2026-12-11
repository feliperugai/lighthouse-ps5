#!/usr/bin/env python3
# Lighthouse for the PlayStation 5 - package the wood-and-honey title artwork.
#
#   python3 ps5/art/make-title-art.py      ps5/sce_sys/icon0.png, pic0.dds and pic1.dds
#     --backgrounds                        the two .dds only: the icon is kept in git
#
# Sources live in art/title/; no ROM assets are needed. Needs Pillow and numpy.
# SPDX-License-Identifier: MIT
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image


def main():
    ps5 = Path(__file__).resolve().parent.parent
    source = ps5 / "art/title"
    out = ps5 / "sce_sys"
    out.mkdir(parents=True, exist_ok=True)

    if "--backgrounds" not in sys.argv[1:]:
        with Image.open(source / "avatar.png") as avatar:
            avatar.convert("RGB").resize((512, 512), Image.Resampling.LANCZOS).save(out / "icon0.png")

    subprocess.check_call([
        sys.executable, str(ps5 / "tools/png-to-title-dds.py"),
        str(source / "background.png"), str(out / "pic0.dds"),
    ])
    shutil.copyfile(out / "pic0.dds", out / "pic1.dds")
    print(f"Title artwork ready: {out}")


if __name__ == "__main__":
    main()
