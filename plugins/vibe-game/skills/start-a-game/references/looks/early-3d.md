# Early 3D

![target](pictures/early-3d-1.jpg) ![target](pictures/early-3d-2.jpg)

**In one sentence:** Blocky shapes, coarse swimming textures, and fog or darkness where the world ends.
**Fits:** slow horror, dreamlike exploration, short games by small teams. **Costs:** little art time; some work to switch modern smoothness off. **Avoid when:** players must see far or aim precisely.

## Numbers

Measured with `look.py` (skill `match-the-look`) on the two pictures above. Aim between the two values, give or take 15%.

| what (%, as printed) | picture 1 | picture 2 | what it means for you |
|---|---|---|---|
| brightness_middle | 35.1 | 15.5 | fog place or lava place: both stay in the lower half |
| nearly_black_area | 0.0 | 13.1 | fog hides the distance, or black does |
| highlights_brightest_1pct | 47.3 | 53.7 | low: nothing glows, nothing glares |
| contrast_spread | 9.2 | 10.8 | low: a flat picture is part of the look |
| colour_strength | 6.8 | 27.3 | grey fog or strong coloured light |
| strongest two shares | blue 89.8, orange 4.1 | red 66.7, orange 32.9 | one colour rules each place |
| warm_of_warm_and_cold | 7.5 | 100.0 | one mood per place. **Choose one side, never the middle.** |
| fine_detail | 2.1 | 2.6 | low: textures are coarse, not rich |

**These pictures cheat.** Textures are coarse, but edges and dots are drawn finer than a 320 x 240 picture allows. And no still picture shows the wobble: corners jump, textures bend. Judge that in motion.

## How to get there

1. Light: colour per corner of the shapes, no real shadows, only a round dark spot under figures.
2. Surfaces: textures of 64 x 64, no smoothing, few colours. Bend them on purpose (no perspective correction).
3. Camera or grid: draw at 320 x 240 and enlarge without smoothing. Let corners snap to whole pixels, that makes the wobble.
4. Last touch: reduce to 32 steps per colour channel with a 4 x 4 dot pattern. Fog in the colour of the sky, here `#6d7790`.

## Limits to put into the plan

- 320 x 240 pixels, 15-bit colour with a 4 x 4 dot pattern, no perspective correction: [hardware notes on a console of that time](https://psx-spx.consoledev.net/graphicsprocessingunitgpu/).
- At most about 180,000 textured polygons per second, so 6,000 per picture at 30 pictures per second: [technical data](https://en.wikipedia.org/wiki/PlayStation_technical_specifications), divided by 30.
- Figure 300 to 600 triangles: `guess`.
- Fog closes the view after 20 to 30 m: `guess`.

## What usually goes wrong

- Looks like a modern game with bad textures -> the picture is still drawn at full resolution.
- Unpleasant to play -> too much wobble; make it weaker near the camera and offer a switch.
- Fog looks like a wall -> fog and sky have different colours.

## Words for an image generator

Screenshot from a late-1990s console 3D game, landscape format. Rendered at about 320 by 240 pixels and enlarged with hard pixels, very few polygons with crooked edges, small coarse 64-pixel textures that look warped, no smooth filtering, colour dithering, no real shadows except a round spot, short view distance hidden by grey-blue fog. A foggy empty village square with a stone fountain, bare trees made of flat crossed cards, a blocky original character in a brown coat seen from behind. No interface, no text, no logos.
