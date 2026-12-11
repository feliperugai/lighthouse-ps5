<div align="center">

<img src="docs/images/banner.png" alt="Lighthouse for PlayStation 5" width="100%">

**Banjo-Kazooie, running natively on a jailbroken PS5.** 🐻🐦

**English** · [Português (Brasil)](README.ptbr.md)

[Install](docs/install.md) · [Features](docs/features.md) · [DualSense](docs/dualsense.md) · [Themes and languages](docs/mods.md) · [Build](docs/building.md)

</div>

> [!IMPORTANT]
> **Upstream: [HarbourMasters/Lighthouse](https://github.com/HarbourMasters/Lighthouse).** The game is
> Lighthouse: all the work of bringing Banjo-Kazooie to modern platforms is by its team (Malkierian, JeodC,
> Caladius, aMannus and the other contributors). This is an unofficial port that only adds what the PS5 needs.
> Please don't report problems found here to them.

> [!NOTE]
> **No game data is included.** You need your own copy of Banjo-Kazooie for the Nintendo 64.

## 📸 What it looks like

| | |
| :---: | :---: |
| ![Spiral Mountain](docs/images/level.jpg) | ![Choosing a game, with PlayStation buttons](docs/images/select-en.jpg) |
| **Banjo's house** | **PlayStation buttons in the game's own text** |
| ![The menu](docs/images/menu-en.jpg) | ![The first start](docs/images/first-en.jpg) |
| **The menu, in wood and honey** | **The first start** |

<sub>Taken from the PC preview, with the game's original textures.</sub>

## ✨ What this port adds

| | |
| --- | --- |
| 🚀 **Native 4K** | A Vulkan renderer: about 60 frames a second in 4K on the first run |
| 🎮 **PlayStation buttons** | Dialog says ✕ and L2, not A and Z, and follows your bindings |
| 🍯 **A menu of its own** | Wood, honey and honeycombs, made for the controller, with a card that explains each option |
| 🎨 **Themes** | Change textures, letters and icons without leaving the game |
| 💡 **DualSense** | Light, adaptive triggers, speaker, gyroscope and haptics |
| 🌎 **Languages** | Follows the console's language; the menu is also in Brazilian Portuguese |
| 🔭 **Extras** | Field of view from 80% to 150%, and faster transitions |

On top of everything Lighthouse has: widescreen, enhancements, randomizer and mods.
See [all the features](docs/features.md) and [what changed in each version](CHANGELOG.md).

## 🧩 Status

It runs: the first start on a console was on 10 December 2026, on a PS5 Slim.

| | State |
| --- | --- |
| Starting, converting the ROM, 4K picture | ✅ Seen on the console |
| Portuguese, from the console's language | ✅ Seen on the console |
| DualSense: heavier L2, light that follows your health, damage sound, chimes | ✅ Tried on the controller |
| DualSense: the rest (gyroscope, haptics, other effects) | 🧪 Not yet tried on a controller |
| The menu: controller, description card | ✅ Seen on the console |
| Jigsaw transition when skipping the intro | ✅ Seen on the console |
| PlayStation buttons in dialog, dialog lines scrolling up | ✅ Seen on the console |
| Field of view, faster transitions | ✅ Seen on the console |
| Themes | 🖥️ Seen on a PC only |

## ⚡ Quick start

1. Get the title from [Releases](../../releases), or [build](docs/building.md) it.
2. Copy `PPSA99464` to `/data/homebrew/` on the console.
3. Copy your `.z64` ROM to `/data/lighthouse/`.
4. Open the game. The first time, it converts the ROM in about a minute.

Press the **touch pad** to open the menu. The details are in [Install](docs/install.md).

## 🙏 Credits

- **[HarbourMasters/Lighthouse](https://github.com/HarbourMasters/Lighthouse)**: the game (upstream),
  built on the Banjo-Kazooie decompilation.
- [libultraship](https://github.com/Kenix3/libultraship) (Kenix3 and contributors) and
  [Torch](https://github.com/HarbourMasters/Torch): the engine and the ROM converter.
- [damiantw/PS5_Shipwright](https://github.com/damiantw/PS5_Shipwright): the PS5 layer and the
  engine's Vulkan renderer, which this port adapts.
- [griches/PS5_Ghostship](https://github.com/griches/PS5_Ghostship) (Gary Riches): where that layer began.
- [mihawk-99](https://github.com/mihawk-99) (Mihawk): PS5_Vulkan, PS5_Mesa and PS5_PayloadSDK.
- [ps5-payload-dev/sdk](https://github.com/ps5-payload-dev/sdk) (John Törnblom).
- [Kenney's input prompts](https://github.com/tanuki-billie/kenney-input-prompts) (CC0) and the
  [Grandstander](https://github.com/Etcetera-Type-Co/Grandstander) font (SIL OFL 1.1).

## ⚖️ License

GPL-3.0 for the whole and for a built title; each file keeps the license it came with. See
[`LICENSING.md`](LICENSING.md). Lighthouse's own code is CC0 1.0.

Banjo-Kazooie is a trademark of Microsoft/Rare. This project is not affiliated with Microsoft,
Rare, Nintendo, Sony or HarbourMasters.
