# Licences

The repository as a whole, and any title built from it, is offered under the GNU
General Public License, version 3 ([`LICENSE`](LICENSE)). Its files come from
projects under several licences, each compatible with that; every source file
names its own in its header, and may also be used under that licence alone.

| Path | Licence | Text |
| --- | --- | --- |
| `ps5/tools/png-to-title-dds.py` (encoder from PS5 RetroArch, by Mihawk) | GPL-3.0-or-later | [`licenses/GPL-3.0.txt`](licenses/GPL-3.0.txt) |
| `ps5/tools/make-o2r.py` (approach after mshivam019/oot64-ps5's `make-playstation-prompts.py`) | GPL-3.0-or-later | [`licenses/GPL-3.0.txt`](licenses/GPL-3.0.txt) |
| `ps5/art/prompts/` (Kenney Input Prompts 1.1, PlayStation symbols, built into `ps5.o2r`) | CC0 | [`ps5/art/prompts/LICENSE.txt`](ps5/art/prompts/LICENSE.txt) |
| `ps5/art/font/` (Grandstander, by The Grandstander Project Authors, at one weight, built into `ps5.o2r`) | SIL OFL 1.1 | [`ps5/art/font/OFL.txt`](ps5/art/font/OFL.txt) |
| `ps5/art/make-menu-art.py`, `ps5/art/menu/`, `docs/images/banner.png` (drawn for this port) | GPL-3.0-or-later | [`licenses/GPL-3.0.txt`](licenses/GPL-3.0.txt) |
| `docs/images/*.jpg` (pictures of the game running, to show what the port does) | the game is Microsoft/Rare's | |
| `ps5/src/platform.c`, `ps5/src/platform.h` and the tools taken from the PS5 Vulkan Template (by Mihawk) | MIT | [`licenses/MIT.txt`](licenses/MIT.txt) |
| The rest of `ps5/src/`, `ps5/tools/`, `ps5/cmake/` and `ps5/art/*.sh` (written for this port and the ports before it) | MIT | [`licenses/MIT.txt`](licenses/MIT.txt) |
| `ps5/sdl/` (SDL2 drivers for the console) and `ps5/patches/sdl.patch` | Zlib, as SDL | [`licenses/Zlib.txt`](licenses/Zlib.txt) |
| `ps5/third_party/volk/` | MIT | `ps5/third_party/volk/LICENSE.md` |
| `ps5/patches/lighthouse.patch`, `libultraship.patch`, `torch.patch` | as the projects they change (Lighthouse: CC0-1.0; the others: MIT) | in each project's source |

## What is built from elsewhere

Nothing below is stored in this repository; the build takes each from its own
project, under that project's licence.

| Part | Project | Licence |
| --- | --- | --- |
| The game's code (**upstream**) | [Lighthouse](https://github.com/HarbourMasters/Lighthouse), by HarbourMasters | CC0-1.0 (its own `LICENSE.md`) |
| Audio codecs | ogg, vorbis, opus, opusfile (Xiph.Org) | BSD-3-Clause |
| The N64 layer and renderer | [libultraship](https://github.com/Kenix3/libultraship) | MIT |
| The ROM's conversion | [Torch](https://github.com/HarbourMasters/Torch) | MIT |
| Windowing, input and sound output | [SDL2](https://github.com/libsdl-org/SDL) | Zlib |
| Shader compilation | [shaderc](https://github.com/google/shaderc), glslang, SPIRV-Tools | Apache-2.0; BSD-3-Clause and others (glslang) |
| The menu | Dear ImGui | MIT |
| Smaller libraries | libzip, spdlog, nlohmann/json, tinyxml2, yaml-cpp, dr_libs, stb, Monocypher, prism | BSD-3-Clause, MIT, public domain and similar |
| The Vulkan driver | RADV from [PS5_Mesa](https://github.com/mihawk-99/PS5_Mesa), linked by [PS5_Vulkan](https://github.com/mihawk-99/PS5_Vulkan) | MIT (Mesa); GPL-3.0 (PS5_Vulkan's tools) |
| The platform layer and SDK | [PS5_PayloadSDK](https://github.com/mihawk-99/PS5_PayloadSDK) | GPL-3.0 |

## A built title

A built `eboot.bin` links the GPL-3.0 platform layer with everything above, so
a title as distributed is under **GPL-3.0**. It holds no game data: the player
supplies their own ROM. This is my reading of the licences, not a review; no
release has been made.

## Origin

The game is [HarbourMasters/Lighthouse](https://github.com/HarbourMasters/Lighthouse), the upstream of this
port. The console layer (`ps5/`) is taken from [damiantw/PS5_Shipwright](https://github.com/damiantw/PS5_Shipwright),
itself from [griches/PS5_Ghostship](https://github.com/griches/PS5_Ghostship) by Gary Riches, adapted here for
Lighthouse. It sits on Mihawk's ([mihawk-99](https://github.com/mihawk-99)) PS5_Vulkan, PS5_Mesa,
PS5_PayloadSDK and PS5_VulkanTemplate.
