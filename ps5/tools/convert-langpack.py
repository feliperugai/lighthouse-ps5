#!/usr/bin/env python3
# Lighthouse for the PlayStation 5 - bring an old language pack up to the current format.
#
#   python3 ps5/tools/convert-langpack.py OLD.o2r NEW.o2r BK.o2r FOLDER [pal|jp|us]
#
# Packs with a langinfo of version 1 number their assets as the ROM they came from did,
# and today's Lighthouse refuses those that are not US 1.0. This renumbers them with the
# table Torch itself uses (vendor/lighthouse/assets/yaml/<region>/*/assets.yaml, `ids`),
# takes each asset's name from your own bk.o2r, moves them under assets/lang/FOLDER/ ("pt-br",
# say: at the game's own paths they would stand in for its texts in every language), writes langinfo as version 2 and drops
# the Lighthouse version it was made for. The texts are not changed. The region defaults to pal.
#
# SPDX-License-Identifier: MIT
import re
import struct
import sys
import zipfile
from pathlib import Path

ASSET = re.compile(r"^(.*/)ASSET_([0-9A-F]+)_(.*)$")
REVISION = {"pal": "pal/rev0", "jp": "jp/rev0", "us": "us/rev1"}


def read_ids(path):
    ids, inside = {}, False
    for line in open(path):
        if re.match(r"\s+ids:", line):
            inside = True
        elif inside:
            m = re.match(r"\s+(0x[0-9a-fA-F]+|\d+): ?(\S*)", line)
            if not m:
                break
            ids[int(m[1], 0)] = int(m[2], 0) if re.match(r"0x|\d", m[2]) else None
    if not ids:
        sys.exit(f"no ids table in {path}")
    return ids


def main_names(archive):
    """The asset's own entry, the shortest of its family: {id: path}."""
    names = {}
    for name in archive.namelist():
        m = ASSET.match(name)
        if m:
            i = int(m[2], 16)
            if i not in names or len(name) < len(names[i]):
                names[i] = name
    return names


def main():
    if len(sys.argv) not in (5, 6):
        sys.exit("usage: convert-langpack.py OLD.o2r NEW.o2r BK.o2r FOLDER [pal|jp|us]")
    if not re.fullmatch(r"[a-z0-9-]+", sys.argv[4]):
        sys.exit("FOLDER: small letters, digits and hyphens, like pt-br")
    old, new = zipfile.ZipFile(sys.argv[1]), sys.argv[2]
    if Path(new).exists():
        sys.exit(f"{new} exists already")
    region = REVISION[sys.argv[5] if len(sys.argv) == 6 else "pal"]
    yaml = Path(__file__).resolve().parents[2] / "vendor/lighthouse/assets/yaml" / region / "assets.yaml"
    ids, base, pack = read_ids(yaml), main_names(zipfile.ZipFile(sys.argv[3])), main_names(old)
    info = old.read("langinfo")
    if struct.unpack_from("<I", info)[0] != 1:
        sys.exit("this pack's langinfo is not version 1: nothing to convert")

    out, dropped = {}, []
    for name in old.namelist():
        data, m = old.read(name), ASSET.match(name)
        if name in ("portVersion", "assets/portVersion"):
            continue  # a pack with none is taken as a custom one, good for any version
        if name == "langinfo":
            data = struct.pack("<I", 2) + info[4:]
        if m:
            i = int(m[2], 16)
            target = ids.get(i, i)
            if target is None or target not in base:
                dropped.append(name)
                continue
            name = base[target] + name[len(pack[i]):]
            name = f"assets/lang/{sys.argv[4]}/" + name.removeprefix("assets/")
        if name in out:
            sys.exit(f"two entries want to be {name}")
        out[name] = data
    with zipfile.ZipFile(new, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in out.items():
            z.writestr(zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0)), data, zipfile.ZIP_DEFLATED)
    print(f"{len(out)} entries written, {len(dropped)} left out")
    for name in dropped:
        print("  left out:", name)


main()
