# Wet neon night

![target](pictures/wet-neon-night-1.jpg) ![target](pictures/wet-neon-night-2.jpg)

**In one sentence:** A dark street whose wet road doubles every coloured light.
**Fits:** driving, crime and stealth, night parts of an open city. **Costs:** graphics card (reflections, many lights, rain). **Avoid when:** players must find small things on the ground: the reflections hide them.

## Numbers

Measured with `look.py` (skill `match-the-look`) on the two pictures above. Aim between the two values, give or take 15%.

| what (%, as printed) | picture 1 | picture 2 | what it means for you |
|---|---|---|---|
| brightness_middle | 11.3 | 14.1 | dark, but the road and the walls still show |
| nearly_black_area | 8.4 | 2.1 | under a tenth is really black |
| highlights_brightest_1pct | 73.8 | 70.8 | signs and lamps are bright, but they are small |
| contrast_spread | 12.2 | 14.2 | most of the picture sits close together in the dark |
| colour_strength | 9.3 | 10.6 | low: colour lives in small spots, the walls stay grey |
| strongest two shares | teal 34.2, violet_pink 33.7 | teal 34.2, orange 27.1 | cold teal against one warm or pink partner |
| warm_of_warm_and_cold | 46.8 | 54.5 | half warm, half cold: hang a cold sign opposite a warm one |
| fine_detail | 3.8 | 4.5 | rain and rough asphalt, no more |

## How to get there

1. Light: street lamps nearly white, signs as coloured lights in three colours, for example magenta, amber `#f8b336` and teal `#19c5bd`. Night sky dark blue, never pure black. Every sign must also colour the wall next to it.
2. Surfaces: wet asphalt is darker and smoother than dry asphalt. Puddles mirror sharply, the rough road stretches the light into long streaks. You need both on one road.
3. Camera or grid: low, looking along the street, so that the streaks run towards the player.
4. Last touch: thin haze around lamps, a little glow on the signs only, thin rain.

## Limits to put into the plan

- Three sign colours per street: `measured` (counted by eye on both pictures).
- Brighter than half the scale: 2 to 5% of the picture. Strong colour: 1.5 to 4.3%. `measured`
- Base colour of worn asphalt 0.08, of fresh asphalt 0.02 (scale 0 to 1): [measured base colours](https://dev.epicgames.com/documentation/en-us/unreal-engine/physically-based-materials-in-unreal-engine). Wet is darker still: [wet surfaces](https://seblagarde.wordpress.com/2013/03/19/water-drop-3a-physically-based-wet-surfaces/).
- At most four fixed lights with shadows may overlap in one spot (rule of one engine, check yours): [stationary lights](https://dev.epicgames.com/documentation/en-us/unreal-engine/stationary-light-mobility-in-unreal-engine).

## What usually goes wrong

- The road looks like a mirror or like plastic -> roughness: puddles and road have the same value.
- Everything glows, nothing stands out -> too many signs, or glow on the whole picture.
- Black holes between the lights -> `nearly_black_area` over 10%: add weak blue light from the sky.

## Words for an image generator

Realistic real-time 3D graphics, untouched game screenshot, landscape format. A narrow city street at night in the rain, camera at eye height in the middle of the road. Signs are plain glowing tubes and panels in simple shapes (circles, bars, waves) in magenta, teal and amber, never letters. Wet asphalt mirrors them in long broken streaks, puddles are sharper than the rough road. Thin rain, light haze around lamps, dark walls that still show windows and pipes. Deep blue-black shadows, only small areas are really bright. No people, no interface, no text, no logos.
