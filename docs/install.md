# 📦 Install

[← Back](../README.md) · [Português](pt-br/instalar.md)

## What you need

- A jailbroken PS5 that opens titles from `/data/homebrew`, with
  [ShadowMount+](https://github.com/drakmor/ShadowMountPlus) for instance. Tried on a PS5 Slim, firmware 13.20.
- An FTP connection to it.
- The title, from [Releases](../../../releases) or [built](building.md): the `PPSA99464` folder, about 68 MB.
- Your own Banjo-Kazooie ROM.

## Steps

1. Copy the `PPSA99464` folder to `/data/homebrew/`.
2. Create `/data/lighthouse/` and copy the ROM there. Its name doesn't matter, as long as it ends in `.z64`.
3. Wait for the game to show up on the home screen, and open it.
4. Answer **✕ Yes** when it says it found a ROM. Converting it takes about a minute, the first time only.

## Where things are

| On the console | What it is |
| --- | --- |
| `/data/homebrew/PPSA99464/` | The game's program. Replace it to update |
| `/data/lighthouse/` | Everything of yours: ROM, saves and settings. Updates leave it alone |
| `/data/lighthouse/saves/` | Saves |
| `/data/lighthouse/mods/` | Mods; language packs in `mods/~lang/` |
| `/data/lighthouse/themes/` | [Themes](mods.md) |
| `/data/lighthouse/logs/Lighthouse.log` | The log, for when something goes wrong |

## Supported ROMs

The same as Lighthouse, in `.z64` format:

| Version | SHA-1 |
| --- | --- |
| US 1.0 | `1fe1632098865f639e22c11b9a81ee8f29c75d7a` |
| US 1.1 | `ded6ee166e740ad1bc810fd678a84b48e245ab80` |
| Japan | `90726d7e7cd5bf6cdfd38f45c9acbf4d45bd9fd8` |
| PAL | `bb359a75941df74bf7290212c89fbc6e2c5601fe` |

## When something goes wrong

| What happens | What to do |
| --- | --- |
| It doesn't find the ROM | See that it is in `/data/lighthouse/` and ends in `.z64` |
| It stutters in new places | Shaders are being prepared; they are kept for the next time |
| It closed while using a DualSense feature | Open it again: [that feature stays off](dualsense.md#-if-the-game-closes) |
