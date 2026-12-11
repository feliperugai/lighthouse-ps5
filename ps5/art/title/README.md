# Title artwork

The avatar and background share the menu's carved walnut, amber honey and honeycomb palette, with a lighthouse, golden jigsaw piece and red feathers. They are original illustrations; no ROM assets are used.

- `avatar.png`: square source for `ps5/sce_sys/icon0.png` (512 × 512).
- `background.png`: panoramic source for `pic0.dds` (home screen) and `pic1.dds` (startup), both 3840 × 2160 BC7_UNORM DDS. The left half leaves space for the console UI.

Run `python3 ps5/art/make-title-art.py` before packaging the title. The source PNGs are retained so rebuilding does not require image generation.

Created with the built-in image generation tool. Final prompts follow; the avatar was supplied as a style reference for the background.

## Avatar prompt

Use case: stylized-concept.
Asset: square full-bleed game avatar, 1:1.
Create an original illustrated emblem: a chunky red-and-cream striped lighthouse with a brilliant warm golden lantern, rising from a small stylized grassy coastal rock. In front of its base sits one large three-dimensional golden jigsaw puzzle piece. Two red feathers with gold tips tuck behind that puzzle piece. Dark carved walnut wood framing with small amber honey drips at the top corners and restrained hexagonal honeycomb carving at the lower corners. Deep teal evening sky and a hint of blue sea.
Premium whimsical adventure-game illustration with tactile sculpted forms, rounded geometry, rich painterly shading, warm honey illumination, clean strong silhouettes. Palette dark walnut brown, amber gold, cream, warm red, deep teal blue. Cozy handcrafted game-menu identity.
The lighthouse is dominant, the puzzle piece is large and readable, the feathers are secondary. Centered composition fills the square edge-to-edge, no external margin, legible at small icon size. No characters, no text, no lettering, no logos, no watermark, no mockup.

## Background prompt

Use case: stylized-concept.
Asset type: wide panoramic 16:9 background for a PS5 home screen, intended for export to 3840x2160.
Reference image: use the supplied square avatar ONLY as the style/palette/lighthouse/material reference. Create a new wide landscape composition, not a stretched avatar.
Primary request: a charming coastal adventure landscape in the exact same painterly tactile illustrated style, dark carved walnut, golden honey and deep teal palette. A chunky red-and-cream striped lighthouse with glowing golden lantern stands on a grassy rocky headland in the RIGHT THIRD of the frame. A large golden jigsaw puzzle piece rests at its foot, beside two red feathers tipped in gold and a few amber honeycomb cells. Stylized deep teal sea and distant soft islands, warm dusk near horizon and dark teal clouded sky. A broad soft amber beam crosses gently into the left sky.
Composition is essential: 16:9 panoramic. Lighthouse and recognizable adventure objects grouped in the rightmost 40%; leftmost 50% is quiet dark teal sky and calm sea with very little detail to accommodate white PS5 title and controls. Thin irregular carved wood and a trace of honey only along extreme upper-right and lower-right edges, no thick enclosing frame. Atmospheric depth, subtle lush grass, soft rocks. Warm light focused on the lighthouse and objects. No focal objects in the left half.
Original artwork, premium rounded sculptural adventure-game illustration, readable silhouette and cozy walnut/honey menu identity matching reference.
No characters, no text, no letters, no logos, no watermark, no mockup. Full bleed opaque landscape artwork.
