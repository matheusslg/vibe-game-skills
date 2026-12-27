# Ink noir

![target](pictures/ink-noir-1.jpg) ![target](pictures/ink-noir-2.jpg)

**In one sentence:** Black shapes, white light, and one red thing that matters.
**Fits:** detective stories, stealth, short stylish action. **Costs:** readability: figures vanish in black, so each scene is lit by hand. **Avoid when:** players must find many different things, or the game is long and hectic.

## Numbers

Measured with `look.py` (skill `match-the-look`) on the two pictures above. Aim between the two values, give or take 15%.

| what (%, as printed) | picture 1 | picture 2 | what it means for you |
|---|---|---|---|
| brightness_middle | 1.1 | 6.7 | more than half of the picture is ink |
| nearly_black_area | 66.3 | 38.2 | 40 to 65%: black is the paper of this look |
| highlights_brightest_1pct | 100.0 | 100.0 | pure white |
| contrast_spread | 35.2 | 40.7 | 40.7 is the highest of all looks in this bank |
| colour_strength | 2.0 | 0.8 | nearly zero, because colour covers so little |
| strongest two shares | red 99.8, orange 0.2 | red 98.2, orange 0.9 | only the accent colour exists |
| warm_of_warm_and_cold | 100.0 | 99.6 | says nothing here |
| fine_detail | 12.1 | 15.9 | high: hatching, rain, tiles |

Picture 1 has a soft grey glow around the figure. A strict version has none: decide this before you build the light.

## How to get there

1. Light: one hard white light per scene, no weak light from all sides. Light shapes on the floor show the way.
2. Surfaces: two steps, black or white; brush marks and hatching where they meet. Bricks and tiles only near the light.
3. Camera or grid: side view, or high and far. Put figures in front of white or give them a white edge.
4. Last touch: the accent, red `#e71720`, only on what matters for the story or the next step.

## Limits to put into the plan

- Accent on 0.3 to 0.5% of the picture, on one or two things: `measured`.
- Grey tones (hatching, soft edges) on 12 to 18% of the picture: `measured`.
- Red `#e71720` on black has a contrast of 4.5 : 1 (calculated); at least 3 : 1 is wanted: [contrast rule for web pages](https://www.w3.org/WAI/WCAG21/Understanding/non-text-contrast.html), used here as a guide.
- One hard light per scene, two at most: `guess`.

## What usually goes wrong

- The player cannot find the figure -> black on black; move the light behind it or add a white edge.
- The picture turns grey -> soft shadows or light from the sky are still on.
- The accent means nothing -> it is used for decoration.

## Words for an image generator

A video game world in black ink, landscape format. Pure black and white with hard edges, bold brushed shapes, no grey except rough hatching, and exactly one accent colour, red, on very few things. An empty railway station hall seen from a high camera: tall arched windows throw hard white shapes of light over a black floor, benches, iron columns, one forgotten red suitcase in the light. The suitcase is the only colour. No characters, no interface, no text, no logos.
