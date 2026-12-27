# Dark interior horror

![target](pictures/dark-interior-horror-1.jpg) ![target](pictures/dark-interior-horror-2.jpg)

**In one sentence:** One weak light, and black where it does not reach.
**Fits:** horror, stealth, slow exploration. **Costs:** testing on many screens; one light with very good shadows. **Avoid when:** the game is played outdoors, on phones or in bright rooms.

## Numbers

Measured with `look.py` (skill `match-the-look`) on the two pictures above. Aim between the two values, give or take 15%.

| what (%, as printed) | picture 1 | picture 2 | what it means for you |
|---|---|---|---|
| brightness_middle | 13.9 | 4.2 | picture 1 is the bright end, picture 2 the dark end; do not go below |
| nearly_black_area | 10.1 | 47.9 | the big choice: a lit room with black doors, or a black room with one beam |
| highlights_brightest_1pct | 60.8 | 27.8 | the lamp is bright, the window beam is not |
| contrast_spread | 11.7 | 5.4 | low: few steps between dark and very dark |
| colour_strength | 18.7 | 6.0 | the warm lamp colours the walls, moonlight hardly does |
| strongest two shares | orange 99.7, yellow 0.3 | teal 87.5, blue 12.5 | one lamp, one colour |
| warm_of_warm_and_cold | 100.0 | 0.0 | one light has one colour. **Choose one side, never the middle.** |
| fine_detail | 2.4 | 1.5 | low: the dark swallows detail |

## How to get there

1. Light: one source per room. Either a warm bulb (pool `#d29346`, walls near the camera `#372613`) or cold light from a small window (`#516a85`). Let it bounce weakly, or the walls vanish.
2. Surfaces: peeling paint, wet tiles, old wood. Wet floors carry the light towards the player.
3. Camera or grid: first person; the light far ahead, open black doors at the sides.
4. Last touch: a brightness setting at the first start with a test picture. Little grain.

## Limits to put into the plan

- One main light per room: `measured` (counted by eye).
- Nearly black area at most about 50%: `measured`. A first try with 74% and a brightest 1% of only 12.9 was thrown away: too dark to play.
- A failing lamp may flash at most three times in any one second: [three flashes rule](https://www.w3.org/WAI/WCAG21/Understanding/three-flashes-or-below-threshold.html).
- Old bulb about 2,400 K: [colour temperature table](https://en.wikipedia.org/wiki/Color_temperature).

## What usually goes wrong

- Players see nothing -> `brightness_middle` below 4: raise the bounced light, not the lamp.
- Black looks grey -> fog or automatic exposure lifts the dark; fix the exposure by hand.
- Not scary, only dark -> no clear light to walk to, no black door beside the way.

## Words for an image generator

Realistic real-time 3D graphics, first-person view, untouched game screenshot, landscape format. A long abandoned corridor at night. Only one light: an old warm ceiling lamp about eight metres ahead that makes a clear pool of light. Peeling paint, water stains, open doors that lead into black, wet tiles that reflect the lamp. The far end sinks into black, but walls and floor near the camera stay readable on an ordinary screen. No people, no creature, no blood, no interface, no text, no logos.
