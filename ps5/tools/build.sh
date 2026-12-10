#!/usr/bin/env bash
# Lighthouse for the PlayStation 5 - build the game into dist/<TITLE_ID>/.
#
#   ps5/tools/build.sh [ninja arguments]
#
# Applies the console's patches to vendor/lighthouse (tools/setup-source.sh),
# configures it with the payload SDK's CMake toolchain (once) and
# ps5/cmake/ps5-game.cmake, which gives it SDL2 with the console's drivers and
# the title's link (tools/link-title.sh). The title folder gets eboot.bin,
# sce_sys/ and the licences; tools/assets.sh adds lighthouse.o2r and the ROM
# converter's recipes. No game data is ever part of the build.
#
#   PS5_STACK        llvm/, ps5-payload-sdk/, PS5_Vulkan/, vulkan-headers/ and zlib/
#                    (default .deps/stack; see README.md)
#   PS5_BUILD_DIR    the build tree (default build/game)
#
# (After damiantw/PS5_Shipwright's.)
# SPDX-License-Identifier: MIT
set -euo pipefail

ps5=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
root=$(dirname "$ps5")
stack=$(cd -- "${PS5_STACK:-$root/.deps/stack}" && pwd)
vulkan="$stack/PS5_Vulkan" sdk="$stack/ps5-payload-sdk"
export PS5_CLANG="$stack/llvm/bin/clang" LLVM_CONFIG="$stack/llvm/bin/llvm-config" PS5_PAYLOAD_SDK="$sdk"
export PATH="$stack/llvm/bin:$PATH"
bash "$ps5/tools/setup-source.sh"
sdl=$(bash "$ps5/tools/setup-sdl.sh")
shaderc=$(bash "$ps5/tools/setup-shaderc.sh")
build=${PS5_BUILD_DIR:-$root/build/game}

if [[ ! -f $build/build.ninja ]]; then
    mkdir -p "$build"
    cmake -S "$root/vendor/lighthouse" -B "$build" -G Ninja \
        -DCMAKE_TOOLCHAIN_FILE="$sdk/toolchain/prospero.cmake" \
        -DCMAKE_PROJECT_Lighthouse_INCLUDE="$ps5/cmake/ps5-game.cmake" \
        -DPS5_PORT_DIR="$root" -DPS5_VULKAN_DIR="$vulkan" -DSDL_DIR="$sdl" -DSHADERC_DIR="$shaderc" \
        -DPS5_VULKAN_INCLUDE_DIR="$stack/vulkan-headers/include" -DPS5_ZLIB_INCLUDE_DIR="$stack/zlib/include" \
        -DCMAKE_BUILD_TYPE=Release -DCMAKE_VERBOSE_MAKEFILE=OFF > "$build/configure.log" 2>&1 \
        || { tail -60 "$build/configure.log" >&2; exit 1; }
else
    # (a patch may have brought new files, which CMake finds only when it runs)
    cmake "$build" > "$build/configure.log" 2>&1 || { tail -60 "$build/configure.log" >&2; exit 1; }
fi
ninja -C "$build" "${@:-Lighthouse}"
