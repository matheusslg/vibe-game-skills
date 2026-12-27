# One bit

![target](pictures/one-bit-1.jpg) ![target](pictures/one-bit-2.jpg)

**In one sentence:** Two colours, nothing between them; dots make the greys.
**Fits:** puzzle, mystery, small handheld and web games. **Costs:** readability: every object needs its own clear shape. **Avoid when:** players must react quickly in crowded scenes, or tell things apart by colour.

## Numbers

Measured with `look.py` (skill `match-the-look`) on the two pictures above. Aim between the two values, give or take 15%.

| what (%, as printed) | picture 1 | picture 2 | what it means for you |
|---|---|---|---|
| brightness_middle | 6.8 | 8.6 | this is simply the dark ink: a dark blue or dark green, not black |
| nearly_black_area | 1.5 | 4.3 | **misleading:** the ink lies just above the 4% line of the tool; count the light area instead |
| highlights_brightest_1pct | 94.9 | 99.6 | the light ink, a warm or mint white |
| contrast_spread | 24.0 | 36.5 | picture 1 is mostly night, picture 2 is full of dots |
| colour_strength | 6.4 | 8.0 | only the tint of the two inks |
| strongest two shares | blue 89.3, yellow 6.9 | mint 57.6, green 42.4 | only the tint of the two inks |
| warm_of_warm_and_cold | 9.9 | 0.0 | says nothing here |
| fine_detail | 5.9 | 19.4 | dots cost calm: 19.4 is the highest of all looks in this bank |

**These pictures cheat.** They hold 27,474 and 54,534 different colours instead of 2, and 2.0% and 6.9% of the pixels lie between the two inks. The dots have 5 to 10 px and follow no common grid. In a real game a screenshot has exactly 2 colours: count them.

## How to get there

1. Light: decide for each art pixel: light or dark ink. Compare the brightness with a fixed dot pattern (ordered dithering).
2. Surfaces: large calm areas in one ink; dot patterns only for one or two grey steps. Light lines on the edges of dark objects.
3. Camera or grid: small resolution, enlarged by a whole number. Side view is easiest, 3D needs lines on all edges.
4. Last touch: nothing. No smoothing, no glow, no blur.

## Limits to put into the plan

- Exactly 2 colours in a screenshot: this is the definition of the look.
- Art resolution 400 x 240 on a real one-bit handheld: [its developer manual](https://sdk.play.date/inside-playdate/).
- Contrast between the two inks about 15 : 1: `measured`. For important shapes never below 3 : 1: [contrast rule for web pages](https://www.w3.org/WAI/WCAG21/Understanding/non-text-contrast.html), used here as a guide.
- Light ink on 10 to 27% of the picture: `measured`.

## What usually goes wrong

- Dots crawl while the camera moves -> the pattern sticks to the screen and the world slides under it; tie it to the surfaces or move in steps.
- Objects melt into each other -> same dot pattern side by side; put a plain edge between them.
- Grey pixels at the edges -> smoothing is still on somewhere.

## Words for an image generator

One-bit pixel art game screen, landscape format. Only two colours in the whole picture, a very dark blue-black (#10141c) and a warm off-white (#f2ead8), nothing in between, no grey, no blur. Low resolution with visible square pixels on one regular grid. Grey only through regular dot patterns. A lighthouse on a cliff at night with waves, a path, a small hut and stars, side view, a tiny figure with a lantern. Large calm dark areas, clear light shapes. No interface, no text, no logos. (Afterwards shrink it and force it to two colours.)
