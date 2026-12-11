#!/usr/bin/env bash
# Lighthouse for the PlayStation 5 - build the title with Docker, and nothing else installed.
#
#   ./build.sh            the title folder, into dist/PPSA99464/
#   ./build.sh --zip      and the release's ZIP, into dist/
#   ./build.sh --clean    forget what was built before, and build it all again
#
# On macOS, Linux, or Windows in WSL. The first run downloads about 1.5 GB and takes a while.
#
# SPDX-License-Identifier: MIT
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

repository=feliperugai/lighthouse-ps5
toolchain=ps5-toolchain-1
toolchain_sha256=9c51b5f870e266e20046206b2740112e4a79c1c036ad72e505fc2a2fb1001f87
image=lighthouse-ps5-builder
volume=${LIGHTHOUSE_VOLUME:-lighthouse-ps5-build}

zip=0
for argument in "$@"; do
    case $argument in
    --zip) zip=1 ;;
    --clean) docker volume rm -f "$volume" > /dev/null ;;
    *) sed -n '2,8s/^# \{0,1\}//p' "${BASH_SOURCE[0]}"; exit 2 ;;
    esac
done
docker info > /dev/null 2>&1 || { echo "Docker is not running." >&2; exit 1; }

[[ -f vendor/lighthouse/libultraship/CMakeLists.txt && -f vendor/lighthouse/Torch/CMakeLists.txt ]] ||
    git submodule update --init --recursive

# The PS5's SDK and driver, from this repository's releases
sha256() { if command -v sha256sum > /dev/null; then sha256sum "$1"; else shasum -a 256 "$1"; fi | cut -d' ' -f1; }
archive=.deps/toolchain/$toolchain.tar.xz
if [[ ! -f $archive || $(sha256 "$archive") != "$toolchain_sha256" ]]; then
    mkdir -p .deps/toolchain
    echo "==> Downloading $toolchain"
    # (gh can read the repository while it is private)
    gh release download "$toolchain" -R "$repository" -p "$toolchain.tar.xz" -O "$archive" --clobber 2> /dev/null ||
        curl -fL -o "$archive" "https://github.com/$repository/releases/download/$toolchain/$toolchain.tar.xz"
    [[ $(sha256 "$archive") == "$toolchain_sha256" ]] || { echo "$archive is not what it should be." >&2; exit 1; }
fi

docker build --platform linux/amd64 -t "$image" --build-context toolchain=.deps/toolchain docker
docker run --rm --platform linux/amd64 -v "$PWD:/src" -v "$volume:/w" -e ZIP=$zip -e OWNER="$(id -u):$(id -g)" \
    "$image" bash docker/build-title.sh
