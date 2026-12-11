#!/usr/bin/env bash
# Lighthouse for the PlayStation 5 - the whole build, inside the container (./build.sh runs it).
#
#   /src is this repository, /w a volume that keeps what was built between runs.
#   ZIP=1 also makes the release's ZIP. OWNER=uid:gid is whose the results are.
#
# SPDX-License-Identifier: MIT
set -euo pipefail
cd /src
trap 'chown -R "${OWNER:-0:0}" /src/dist 2>/dev/null || true' EXIT
title=$(python3 -c 'import json; print(json.load(open("ps5/sce_sys/param.json"))["titleId"])')

# the home screen's pictures are made, not kept in git
art=ps5/sce_sys/pic0.dds
if [[ ! -f $art || ps5/art/title/background.png -nt $art || ps5/art/title/avatar.png -nt $art ]]; then
    python3 ps5/art/make-title-art.py
    chown "${OWNER:-0:0}" ps5/sce_sys/*
fi

rm -rf /w/dist
bash ps5/tools/build.sh
bash ps5/tools/assets.sh
rm -rf "dist/$title"
mkdir -p dist
cp -r "/w/dist/$title" dist/
echo "==> dist/$title ($(cat "dist/$title/build_id.txt"))"

if [[ ${ZIP:-} == 1 ]]; then
    if grep -q -e -dirty -e unknown "dist/$title/build_id.txt"; then
        echo "The release's ZIP is made from a clean commit: commit the changes first." >&2
        exit 1
    fi
    python3 - "$title" <<'EOF'
import hashlib, json, pathlib, sys, zipfile
title = sys.argv[1]
# 00.001.000 is 0.1.0
version = ".".join(str(int(n)) for n in json.load(open("ps5/sce_sys/param.json"))["contentVersion"].split("."))
path = pathlib.Path(f"dist/lighthouse-ps5-{version}.zip")
with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as out:
    for file in sorted(pathlib.Path("dist", title).rglob("*")):
        if file.is_file():
            out.write(file, file.relative_to("dist"))
digest = hashlib.sha256(path.read_bytes()).hexdigest()
pathlib.Path(f"{path}.sha256").write_text(f"{digest}  {path.name}\n")
print(f"==> {path} ({path.stat().st_size} bytes)")
EOF
fi
