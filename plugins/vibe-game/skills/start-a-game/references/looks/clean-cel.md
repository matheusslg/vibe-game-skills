# Clean cel

![target](pictures/clean-cel-1.jpg) ![target](pictures/clean-cel-2.jpg)

**In one sentence:** Flat light and flat shadow with a hard edge between them, held together by dark outlines.
**Fits:** adventure, action, games for the whole family. **Costs:** artists' time (clean shapes, shadows set by hand); the outline is drawn as an extra step. **Avoid when:** you depend on bought realistic models: their fine detail fights the flat colours.

## Numbers

Measured with `look.py` (skill `match-the-look`) on the two pictures above. Aim between the two values, give or take 15%.

| what (%, as printed) | picture 1 | picture 2 | what it means for you |
|---|---|---|---|
| brightness_middle | 59.6 | 68.4 | bright |
| nearly_black_area | 0.0 | 0.1 | zero: the outlines are dark brown or violet, thin, and not black |
| highlights_brightest_1pct | 97.0 | 88.3 | clean whites and creams |
| contrast_spread | 20.3 | 22.8 | wide: light and shadow lie far apart |
| colour_strength | 35.9 | 42.8 | high: the realistic looks in this bank stay under 19 |
| strongest two shares | orange 40.7, teal 18.5 | orange 67.0, violet_pink 27.4 | one warm main colour, one or two partners |
| warm_of_warm_and_cold | 67.0 | 99.6 | warm leads; how far is your choice |
| fine_detail | 6.3 | 4.9 | comes from outlines, not from textures |

## How to get there

1. Light: one sun, two steps: lit or shadow. The shadow also changes its hue: cream `#fec77f` turns violet `#944965`, warm stone `#dcbd94` turns blue-grey `#626372`.
2. Surfaces: one plain colour per part. No grain, no stains; draw a few lines where stone or wood splits.
3. Camera or grid: any; keep the outline width in screen pixels, a little thinner far away.
4. Last touch: outlines around objects thicker than lines inside them. No glow, no blur.

## Limits to put into the plan

- Two tones per surface: `measured` (by eye).
- Shadow has 0.4 to 0.5 of the brightness of the lit side (four places, screen values): `measured`.
- Outline 2 to 3 px in a picture 1,536 px wide, that is about 3 to 4 px at 1,920: `measured` (middle value).
- The best palette of 32 colours fits 91% of the pixels of picture 2, but only 60% of picture 1: `measured`. Aim at picture 2.

## What usually goes wrong

- Dirty shadow spots on faces and round parts -> the surface directions (normals) of the model; smooth or set them by hand.
- Outlines flicker far away -> width does not shrink with distance, or no edge smoothing.
- Looks like a filter over a normal game -> textures still carry painted light and grain.

## Words for an image generator

A drawn-looking 3D game with cel shading, untouched game screenshot, landscape format. Every surface has exactly two flat tones, one lit and one shadow, with a hard edge between them, and clean dark outlines of even width. No texture noise, no gradients on objects. A desert canyon camp in late afternoon: a plain hover vehicle under a cloth roof, crates, a water tank, striped rock towers. Purple shadows, orange and cream lit sides. No characters, no interface, no text, no logos.
