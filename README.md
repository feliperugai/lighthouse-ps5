# Lighthouse for PlayStation 5

**English** | [Português (Brasil)](README.ptbr.md)

An unofficial port of **[Lighthouse](https://github.com/HarbourMasters/Lighthouse)**, HarbourMasters'
PC port of *Banjo-Kazooie* (Nintendo 64), that runs natively on a jailbroken PS5.

> **Upstream: [HarbourMasters/Lighthouse](https://github.com/HarbourMasters/Lighthouse)**
>
> The game is Lighthouse. All the work of bringing Banjo-Kazooie to modern platforms (widescreen,
> frame rate, enhancements, randomizer, mods) is by its team: Malkierian, JeodC, Caladius, aMannus
> and the other contributors. This repository only adds what it needs to run on the PS5. It is not
> a HarbourMasters project: please don't report problems found here to them.

**No game data is included.** You need your own copy of Banjo-Kazooie for the Nintendo 64.

## Status

**In development. It builds, but has not been run on a console yet.**

| Step | State |
| --- | --- |
| Repository layout and build environment | Done |
| Vulkan renderer in Lighthouse's engine | Builds |
| Build and package the title | Done |
| Start on the console | To do |
| Convert the ROM on the console | To do |
| Controller, sound and saves | To do |
| PlayStation buttons in the game's text, themes, field of view | Done, seen on a PC only |

## How the upstream is used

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

To update the upstream: move `vendor/lighthouse` to the new revision, apply the patches again with
`ps5/tools/setup-source.sh`, and fix what no longer fits.

## Languages and mods

Lighthouse's mods, custom dialog and language packs work as they do upstream
([its guides](https://github.com/HarbourMasters/Lighthouse/tree/main/docs/modding)): mods go in
`/data/lighthouse/mods/` on the console, language packs in `/data/lighthouse/mods/~lang/`.

The game's language follows the console's when a pack for it is installed, until one is chosen in
the menu (Settings > General > Languages). Lighthouse's own menu is also in Brazilian Portuguese (`ps5/lang/`). Not yet tried
on a console.

**Themes** (Settings > Themes) change the game's textures, letters and icons without leaving it: put
an `.o2r` of alternate assets, or a folder with several, in `/data/lighthouse/themes/`.

Lighthouse refuses packs of the older format (langinfo version 1). `ps5/tools/convert-langpack.py`
brings one up to date; the pack's licence is its author's, so none is included here.

## Build

On x86-64 Linux (a container will do), with `cmake`, `ninja`, `git`, `g++`, `python3` (with Pillow
and numpy) and zlib's headers:

```sh
git submodule update --init --recursive
ps5/tools/build.sh                  # eboot.bin, into dist/PPSA99464/
ps5/tools/assets.sh                 # lighthouse.o2r and the ROM converter's recipes
python3 ps5/art/make-title-art.py   # the icon and the background, before build.sh
```

`PS5_STACK` (default `.deps/stack`) is a folder with the PS5 toolchain: `llvm/` (LLVM 18),
`ps5-payload-sdk/` and `PS5_Vulkan/` (with RADV built), all by mihawk-99 but LLVM, plus
`vulkan-headers/` and `zlib/include/`. The first three come ready in the `deps/` folder of
[longshot-oberon](https://github.com/rimidalv333/longshot-oberon)'s release; there, link
`llvm/bin/clang` as `clang++`, `clang-cpp` and `llvm-clang++`, `llvm-ar` as `llvm-ranlib` and
`llvm-objcopy` as `llvm-strip`.

## Supported ROMs

The same as Lighthouse, in `.z64` format:

| Version | SHA-1 |
| --- | --- |
| US 1.0 | `1fe1632098865f639e22c11b9a81ee8f29c75d7a` |
| US 1.1 | `ded6ee166e740ad1bc810fd678a84b48e245ab80` |
| Japan | `90726d7e7cd5bf6cdfd38f45c9acbf4d45bd9fd8` |
| PAL | `bb359a75941df74bf7290212c89fbc6e2c5601fe` |

## Credits

- **[HarbourMasters/Lighthouse](https://github.com/HarbourMasters/Lighthouse)**: the game (upstream),
  built on the Banjo-Kazooie decompilation.
- [libultraship](https://github.com/Kenix3/libultraship) (Kenix3 and contributors) and
  [Torch](https://github.com/HarbourMasters/Torch): the engine and the ROM converter.
- [damiantw/PS5_Shipwright](https://github.com/damiantw/PS5_Shipwright): the PS5 layer and the
  engine's Vulkan renderer, which this port adapts.
- [griches/PS5_Ghostship](https://github.com/griches/PS5_Ghostship) (Gary Riches): where that layer began.
- [mihawk-99](https://github.com/mihawk-99) (Mihawk): PS5_Vulkan, PS5_Mesa and PS5_PayloadSDK.
- [ps5-payload-dev/sdk](https://github.com/ps5-payload-dev/sdk) (John Törnblom).

## License

GPL-3.0 for the whole and for a built title; each file keeps the license it came with. See
[`LICENSING.md`](LICENSING.md). Lighthouse's own code is CC0 1.0.

Banjo-Kazooie is a trademark of Microsoft/Rare. This project is not affiliated with Microsoft,
Rare, Nintendo, Sony or HarbourMasters.
