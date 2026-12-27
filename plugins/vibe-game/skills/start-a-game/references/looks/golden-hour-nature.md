# Golden hour nature

![target](pictures/golden-hour-nature-1.jpg) ![target](pictures/golden-hour-nature-2.jpg)

**In one sentence:** Long warm light from one side over open land, with pale hills far away.
**Fits:** exploration, riding and walking games, calm adventure. **Costs:** graphics card (grass, trees, long views) and time for plants. **Avoid when:** the game needs the same light for hours: the sun looks wrong as soon as it stands still for a long day.

## Numbers

Measured with `look.py` (skill `match-the-look`) on the two pictures above. Aim between the two values, give or take 15%.

| what (%, as printed) | picture 1 | picture 2 | what it means for you |
|---|---|---|---|
| brightness_middle | 31.9 | 29.9 | a third of the scale, although the sky is bright |
| nearly_black_area | 0.1 | 0.2 | nothing is black, not even under the trees |
| highlights_brightest_1pct | 82.7 | 83.1 | only the sky near the sun |
| contrast_spread | 20.0 | 22.8 | wide: bright sky, dark trees |
| colour_strength | 17.0 | 11.7 | medium; the warm light does the work, not strong paint |
| strongest two shares | orange 84.3, yellow 7.5 | orange 47.9, red 17.8 | orange leads by far |
| warm_of_warm_and_cold | 94.5 | 81.7 | mostly warm; the cold part is sky, sea and far hills |
| fine_detail | 6.0 | 5.1 | high: grass, leaves and stones |

## How to get there

1. Light: one low sun, warm orange, soft-edged long shadows; the sky fills the shadows with weak cool light. Lit rock `#b27646`, the same rock in shadow `#2e2f33`.
2. Surfaces: dry grass, bark, rough stone. Let light shine through leaves and grass at the edges.
3. Camera or grid: sun from the side or slightly in front, a path that leads into the picture, three layers of depth.
4. Last touch: haze that makes far hills lighter and greyer (`#a39791` to `#646770`). No strong orange filter over everything.

## Limits to put into the plan

- Sun 0 to 6 degrees above the horizon (some say up to 10): [golden hour](https://en.wikipedia.org/wiki/Golden_hour_(photography)).
- Sun at the horizon about 1,850 K, clear blue sky away from the sun 15,000 K and more: [colour temperature table](https://en.wikipedia.org/wiki/Color_temperature). Half an hour before sunset start with 3,000 to 3,500 K: `guess`.
- Nearly black area under 0.5%, strong colour under 0.5%: `measured`.
- Single grass blades only for the first 30 m, after that only ground colour: `guess`.

## What usually goes wrong

- Shadows painted blue -> look at `red_minus_blue_dark_third`: +8.9 and +5.9 here. Shadows are less warm, not blue.
- Everything orange -> the sky has lost its blue; the filter is too strong.
- Flat in spite of the low sun -> sun behind the camera, or the sky light is too strong.

## Words for an image generator

Realistic real-time 3D graphics, untouched game screenshot, landscape format. A wide open valley with tall dry grass, a winding dirt path, scattered oaks and layered mountains far away, half an hour before sunset. The low sun stands to the left in front of the camera, grass glows at the edges, long soft shadows, warm golden light, thin haze that makes far hills lighter. Camera at eye height, no person or animal, no interface, no text, no logos.
