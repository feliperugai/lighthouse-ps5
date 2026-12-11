# 🎨 Themes, languages and mods

[← Back](../README.md) · [Português](pt-br/mods.md)

## 🎨 Themes

A theme changes the game's textures, letters and icons, at once and without leaving it. Choose one in
*Settings > Themes*; **Original** is always there.

Put each theme in `/data/lighthouse/themes/`: a pack of alternate assets (`.o2r`), or a folder with several.
Of the packs in a folder, loaded in the order of their names, the last one wins. New themes appear when the game
is next opened.

```
/data/lighthouse/themes/
├── HD interface.o2r          a theme
└── HD everything/            another
    ├── 1-scenery.o2r
    └── 2-letters.o2r
```

The paused game's background is a picture: it changes when you go back to playing.

## 🌎 Languages

The game's language follows the console's when a pack for it is installed, until you choose one in
*Settings > General > Languages*. Put packs in `/data/lighthouse/mods/~lang/`.

Lighthouse refuses packs of the older format (langinfo version 1).
[`ps5/tools/convert-langpack.py`](../ps5/tools/convert-langpack.py) brings one up to date. A pack's licence is
its author's, so none is included here.

The menu's own languages are in [`ps5/lang`](../ps5/lang), one JSON file each: the English text and its
translation.

## 🧰 Mods

Lighthouse's mods and custom dialog work as they do upstream
([its guides](https://github.com/HarbourMasters/Lighthouse/tree/main/docs/modding)). On the console they go in
`/data/lighthouse/mods/`.
