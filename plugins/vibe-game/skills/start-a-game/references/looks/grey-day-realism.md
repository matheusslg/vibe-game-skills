# Grey day realism

![target](pictures/grey-day-realism-1.jpg) ![target](pictures/grey-day-realism-2.jpg)

**In one sentence:** Even light without sun, so the surfaces alone must carry the picture.
**Fits:** survival, investigation, everyday simulation. **Costs:** artists' time: with no light effects, every weak material shows. **Avoid when:** there is little time for materials, or players must be guided by light.

## Numbers

Measured with `look.py` (skill `match-the-look`) on the two pictures above. Aim between the two values, give or take 15%.

| what (%, as printed) | picture 1 | picture 2 | what it means for you |
|---|---|---|---|
| brightness_middle | 49.7 | 46.2 | the middle of the scale, higher than it feels |
| nearly_black_area | 0.1 | 0.0 | practically nothing |
| highlights_brightest_1pct | 90.1 | 87.8 | the sky; no other thing may be as bright |
| contrast_spread | 20.1 | 22.0 | as wide as in the sunny look: bright sky against dark ground |
| colour_strength | 6.3 | 5.7 | very low, but not zero |
| strongest two shares | orange 80.5, yellow 11.8 | orange 49.3, blue 30.6 | warm greys lead; the sea picture adds blue |
| warm_of_warm_and_cold | 99.3 | 63.2 | warm plaster and stone; only water and metal are cold |
| fine_detail | 6.1 | 4.9 | high: cracks, stains, moss, gravel |

## How to get there

1. Light: the whole sky is the lamp, white-grey `#dcdee5`, about 6,500 K. No sun, or one so weak that it draws no edge. Soft dark contact under everything that touches the ground.
2. Surfaces: plaster, asphalt, brick, rust. Each needs large stains, middle-sized cracks and small grain. Colours faded, never pure grey.
3. Camera or grid: eye height; bare trees, cables and roof edges against the sky give the shapes.
4. Last touch: light mist for depth. No glow, no strong colour filter.

## Limits to put into the plan

- Sky light 6,500 K (overcast daylight): [colour temperature table](https://en.wikipedia.org/wiki/Color_temperature).
- Base colours, scale 0 to 1: worn asphalt 0.08, bare soil 0.13, green grass 0.21, fresh concrete 0.51: [measured base colours](https://dev.epicgames.com/documentation/en-us/unreal-engine/physically-based-materials-in-unreal-engine).
- Strong colour 0.0%, nearly black 0.1% or less: `measured`.
- Three to five different wall materials in one view: `guess`.

## What usually goes wrong

- Objects float -> the soft dark contact at the ground is missing.
- Looks like plastic -> roughness has one value everywhere; add stains to it, not only to the colour.
- The picture looks blue and dead -> white balance; the darkest third is slightly warm here (+6.8 and +4.2).

## Words for an image generator

Realistic real-time 3D graphics, untouched game screenshot, landscape format. An ordinary small town street on a fully overcast day, no direct sun, only soft dark contact under objects. Plaster houses in dull beige, grey and faded green, patched dry asphalt, bare trees, cables, a bench, a bin. Even white-grey sky, muted colours, much material detail: stains, cracks, moss. Eye height, no vehicles, no people, no interface, no text, no logos.
