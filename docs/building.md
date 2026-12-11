# 🔨 Build

[← Back](../README.md) · [Português](pt-br/compilar.md)

With [Docker](https://docs.docker.com/get-docker/), and nothing else to set up:

```sh
./build.sh            # the title, into dist/PPSA99464/
./build.sh --zip      # and the release's ZIP
./build.sh --clean    # forget what was built before
```

It works on a Mac, on Linux, and on Windows in WSL; on a Mac with an Apple chip it should, but slowly (it has not
been tried). The first run downloads about 1.5 GB and took a bit over half an hour on an Intel Mac; after that, only
what changed is built.

The compiler comes from [LLVM's official release](https://github.com/llvm/llvm-project/releases/tag/llvmorg-18.1.8).
The PS5's SDK and driver, by mihawk-99, come already built from this repository's
[`ps5-toolchain-1`](../../../releases/tag/ps5-toolchain-1) release, whose `SOURCES.md` says from what. While this
repository is private, that download needs the [GitHub CLI](https://cli.github.com), signed in.

## 🧰 Without Docker

On x86-64 Linux, with `cmake`, `ninja`, `git`, `g++`, `python3` (with Pillow
and numpy) and zlib's headers:

```sh
git submodule update --init --recursive
python3 ps5/art/make-title-art.py   # package the icon and 4K backgrounds from ps5/art/title/
ps5/tools/build.sh                  # eboot.bin, into dist/PPSA99464/
ps5/tools/assets.sh                 # lighthouse.o2r and the ROM converter's recipes
```

`PS5_STACK` (default `.deps/stack`) is a folder with the PS5 toolchain: `llvm/` (LLVM 18),
`ps5-payload-sdk/` and `PS5_Vulkan/` (with RADV built), all by mihawk-99 but LLVM, plus
`vulkan-headers/` and `zlib/include/`. [`docker/Dockerfile`](../docker/Dockerfile) shows how to put it together.

## 🧭 How the upstream is used

Lighthouse's code is not copied here. It is a submodule in `vendor/lighthouse`, pinned to a
revision, with its own submodules (the engine, libultraship, and the ROM converter, Torch). The
changes for the PS5 are kept apart, as patches:

| Path | What it is |
| --- | --- |
| `vendor/lighthouse` | The original Lighthouse (upstream), with no changes committed |
| `ps5/patches/lighthouse.patch` | What changes in Lighthouse |
| `ps5/patches/libultraship.patch` | What changes in the engine, mostly the Vulkan renderer |
| `ps5/patches/torch.patch` | What changes in the ROM converter |
| `ps5/src`, `ps5/sdl` | The console layer: video, controller, sound and files |
| `ps5/tools` | The build and packaging scripts |

## 🏷️ Versions

A version is `MAJOR.MINOR.PATCH`: fixes raise the last number, new features the one before it, and 1.0.0 is for
when it is stable. The same number goes in `contentVersion` of `ps5/sce_sys/param.json` (0.1.0 is `00.001.000`),
which the game shows, in [`CHANGELOG.md`](../CHANGELOG.md) and in the tag (`v0.1.0`). Build a release from a clean commit:
`build_id.txt` must not say `-dirty`.

## ⬆️ Updating the upstream

To update it: move `vendor/lighthouse` to the new revision, apply the patches again with
`ps5/tools/setup-source.sh`, and fix what no longer fits.

## 🖥️ Trying it on a PC

Build `vendor/lighthouse` as it is built upstream, with `-DLIGHTHOUSE_PS5_PREVIEW=1` in the C and C++ flags. The
PC version then has what this port adds for the player, with no console needed. What it would tell a DualSense
goes to the log.

After changing anything in `vendor/lighthouse`, keep it in the patches with
`ps5/tools/setup-source.sh --save`.
