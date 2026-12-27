# Pixel 16

![target](pictures/pixel-16-1.jpg) ![target](pictures/pixel-16-2.jpg)

**In one sentence:** Visible square pixels on one grid, few colours, every one placed on purpose.
**Fits:** platform games, role-playing games from above, small teams. **Costs:** artists' time: each step of an animation is drawn by hand. **Avoid when:** the camera must turn or zoom freely.

## Numbers

Measured with `look.py` (skill `match-the-look`) on the two pictures above. Aim between the two values, give or take 15%.

| what (%, as printed) | picture 1 | picture 2 | what it means for you |
|---|---|---|---|
| brightness_middle | 43.0 | 24.2 | day or evening: choose one per place |
| nearly_black_area | 0.0 | 0.1 | no black, dark blue or violet instead |
| highlights_brightest_1pct | 87.7 | 69.1 | sky, water foam or lit windows |
| contrast_spread | 19.8 | 15.7 | clear steps between figure, ground and background |
| colour_strength | 25.3 | 20.5 | medium; the figure gets the strongest colour |
| strongest two shares | teal 75.9, green 14.1 | violet_pink 37.3, blue 33.3 | one main family of colour per place |
| warm_of_warm_and_cold | 4.1 | 36.7 | mostly cold, with warm windows, roofs or a scarf as signals |
| fine_detail | 4.3 | 5.7 | comes from the pixel steps themselves |

**These pictures cheat.** They hold 162,423 and 238,189 different colours; the best palette of 32 fits only 77% and 68% of the pixels (off by at most 12 of 255). In picture 1 the world is built of squares of 10 to 11 px, the hero of squares of 4.5 to 5 px. In picture 2 a square has 5.5 to 7 px, and the grid drifts. Use them for mood and colour, never cut game graphics out of them. In a real game one art pixel has one size everywhere, and all colours come from one palette file.

## How to get there

1. Light: painted into the tiles, always from the same side. Dark tones shift to blue or violet, light tones to yellow.
2. Surfaces: repeating tiles with a few variants. Shade in three or four steps; use dot patterns rarely.
3. Camera or grid: draw the game at a small size, for example 320 x 180, then enlarge by a whole number (6 gives 1,920 x 1,080). Move the camera in whole art pixels.
4. Last touch: a dark outline for figures only, so that they stand out from the tiles.

## Limits to put into the plan

- Enlarge only by whole numbers: [scaling pixel art](https://docs.godotengine.org/en/stable/tutorials/rendering/multiple_resolutions.html).
- A typical 16-bit console showed 256 colours at once, in 16 groups of 16, one of each group transparent: [palettes](https://wiki.superfamicom.org/palettes).
- 32 to 64 colours for the whole game: `guess`, stricter than the old machine.
- Tiles 16 x 16, hero about 24 art pixels high: `guess`.

## What usually goes wrong

- Pixels of two sizes on the screen -> a figure was scaled or rotated after drawing.
- Pixels shimmer while scrolling -> the camera stops between two art pixels.
- Blurred edges -> texture smoothing is on, or the enlargement is not a whole number.

## Words for an image generator

Genuine 16-bit era pixel art, side-scrolling platform game, landscape format. Very low resolution, enlarged with hard square edges, every art pixel is a visible square on one regular grid. Limited palette of about 32 colours, no gradients, no blur. A forest ruin with mossy stone platforms, a wooden bridge, a waterfall and two background layers. A small original hero, 24 art pixels tall, drawn with squares of the same size as the stones, never finer. No interface, no text, no logos. (Afterwards shrink the picture to one dot per art pixel and reduce it to your palette.)
