# Flat low poly

![target](pictures/flat-low-poly-1.jpg) ![target](pictures/flat-low-poly-2.jpg)

**In one sentence:** Few large triangles, each with one plain colour, in soft light.
**Fits:** puzzle, building and strategy from above, small teams, phones. **Costs:** little: the work is in shapes and colour choice, not in detail. **Avoid when:** the story needs faces with feeling, or players must tell many materials apart.

## Numbers

Measured with `look.py` (skill `match-the-look`) on the two pictures above. Aim between the two values, give or take 15%.

| what (%, as printed) | picture 1 | picture 2 | what it means for you |
|---|---|---|---|
| brightness_middle | 61.3 | 69.7 | bright |
| nearly_black_area | 0.0 | 0.0 | zero: there is no black at all |
| highlights_brightest_1pct | 87.5 | 87.4 | soft white, never glaring |
| contrast_spread | 10.6 | 20.1 | low in one calm place, medium with snow against rock |
| colour_strength | 34.0 | 14.3 | both work: clear colours or pale ones, but one of them for the whole game |
| strongest two shares | mint 44.5, green 27.1 | blue 48.4, violet_pink 23.2 | two neighbours on the colour wheel carry the picture |
| warm_of_warm_and_cold | 22.3 | 27.6 | mostly cold, with one small warm thing as the eye-catcher |
| fine_detail | 1.1 | 1.6 | the most important number: nearly nothing |

## How to get there

1. Light: one gentle sun and much sky light, so that no facet turns black. Shadows soft and tinted, not grey.
2. Surfaces: one colour per facet, no textures, no outlines. The light makes the steps between facets.
3. Camera or grid: from above at an angle, or eye height with big shapes far away.
4. Last touch: mist or paler colours for depth. One warm accent, for example a fire or a red roof.

## Limits to put into the plan

- The best palette of 16 colours fits about 75% of the pixels, one of 32 about 86%: `measured`.
- The darkest 1% still has a brightness of 25 to 27: `measured`.
- Shadow side 0.64 to 0.69 of the lit side (three places, screen values): `measured`.
- Triangles: rock 10 to 40, tree 20 to 60, small house 50 to 150: `guess`.

## What usually goes wrong

- Facets vanish, all looks like soap -> the model is shaded smoothly; switch to flat shading.
- Looks cheap -> facets of equal size everywhere, or too many colours.
- Noisy ground -> facets too small, or each with a random colour.

## Words for an image generator

A low-poly 3D game, untouched game screenshot, landscape format. Every object is made of few large triangles that are clearly visible as flat facets, each facet has one plain colour, no textures, no outlines. Soft even light with one gentle sun and soft shadows. A small island seen from above at an angle: cone-shaped trees, faceted rocks, a wooden pier, a tiny house, a rowing boat, turquoise water with a few facets. A calm palette of about ten colours. No characters, no interface, no text, no logos.
