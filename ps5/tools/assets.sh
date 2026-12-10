#!/usr/bin/env bash
# Lighthouse for the PlayStation 5 - what the title reads besides eboot.bin.
#
#   ps5/tools/assets.sh      lighthouse.o2r (Lighthouse's own fonts, models and shaders),
#                            config.yml and assets/ (the ROM converter's recipes),
#                            and ps5_prompts.o2r (the PlayStation buttons), into dist/<TITLE_ID>/
#
# Torch is built with this machine's compiler to make the archive. No game data.
#
# SPDX-License-Identifier: MIT
set -euo pipefail
ps5=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
root=$(dirname "$ps5")
game="$root/vendor/lighthouse"
build=${PS5_BUILD_DIR:-$root/build/game}
tools="$(dirname "$build")/host-torch"
title_id=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["titleId"])' "$ps5/sce_sys/param.json")
app="${PS5_DIST_DIR:-$root/dist}/$title_id"
bash "$ps5/tools/setup-source.sh"

if [[ ! -f $tools/build.ninja ]]; then
    cmake -S "$game/Torch" -B "$tools" -G Ninja -DCMAKE_BUILD_TYPE=Release
fi
ninja -C "$tools" torch
staging=$(mktemp -d)
trap 'rm -rf -- "$staging"' EXIT
cp -r "$game/port" "$staging/port"
cp -r "$game/libultraship/src/fast/shaders" "$staging/port/shaders"
(cd "$staging" && "$tools/torch" pack port lighthouse.o2r o2r)
mkdir -p "$app/assets"
python3 "$ps5/tools/make-prompts.py" "$app/ps5_prompts.o2r"
cp "$staging/lighthouse.o2r" "$app/lighthouse.o2r"
cp "$game/config.yml" "$app/config.yml"
cp -r "$game/assets/." "$app/assets/"
printf '==> %s (%s bytes)\n' "$app/lighthouse.o2r" "$(stat -c %s "$app/lighthouse.o2r")"
