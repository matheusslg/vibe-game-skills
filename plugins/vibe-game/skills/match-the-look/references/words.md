# What looks wrong, and the word for it

You see that something is wrong but do not know what to ask for? Find the row by what you SEE.

**First models and light, then effects.** A tree made of a cone stays a cone under every effect. In three demonstration videos that explain a dozen such words each, models, plants or whole landscapes changed as well, under the name of an effect; in one of them the largest jump was mostly new models. So replace the placeholders, set sun, sky and exposure, and only then go through this table.

**First say what the thing is in your world, then take the word.** The same grey plate is open water in summer and ice in a snow level: the one needs a mirror image, the other dark ice, cracks and blown snow.

**One word at a time, each with a switch.** Every effect can be turned on and off in the running game, so that the same place is seen with and without it. If nobody can tell which is which, leave it out.

**Too strong is a fault too.** Raise an effect until you see the difference when you switch it, then stop. If somebody who does not know about it names the effect ("nice fog") and not the place, it is too strong.

Sizes and amounts are first guesses to start from. The cost is one as well: measure it with `ab.py` of the skill `measure-first`.

## Surface

| what looks wrong | the word | ask for this | right when | cost |
|---|---|---|---|---|
| The ground is one colour, like paper | colour variation, procedural noise | "Break up the colour of the ground: large soft patches of 3 to 10 m and small ones of 10 to 50 cm, a few percent lighter or darker." | from above no patch repeats, and none catches the eye by itself | cheap |
| Smooth like plastic: no grain, cracks or tracks | normal map (relief drawn by light) | "Give it relief in three sizes: large forms and deep ruts as real shape, hand-wide ripples and fine grain with a normal map." | carry a lamp around it: the side of each bump that faces the lamp is the bright one. If it is the other way round, the map was made for another engine: invert its green channel | cheap |
| Ice, rubber and metal look like the same stuff | roughness | "Give every material its own roughness, and vary it inside the material: worn places smoother, dusty ones duller." | under one lamp: a small sharp spot of light on ice, a wide dull one on rubber | cheap |
| Snow, leaves, wax or skin look like painted plaster | subsurface scattering; for thin things translucency, back light | "Let some light go into the material and come out softly; thin edges glow when the sun is behind them." | sun behind it: thin edges are lighter and keep their colour. Too strong: it glows in the shade too, or looks like wax | medium |

## Light

| what looks wrong | the word | ask for this | right when | cost |
|---|---|---|---|---|
| Things float over the ground | contact shadow, ambient occlusion | "Darken the places where two things touch or come close." | a dark line under every wheel and foot, in the shade too; open ground has not changed. Too strong: dirty corners, dark halos around people | medium to expensive |
| No shadows, or shadows like cut paper | soft shadows | "One main light casts shadows: sharp where the thing touches the ground, softer farther away." | look at a pole: sharp at the foot, soft at the tip, and no flicker while you move | expensive |
| Things do not belong to the place; metal mirrors nothing | environment light, image-based lighting, HDRI sky | "Use the sky as a light and a reflection for everything, not only as a background picture." | put in a chrome ball: it shows this sky. Sides turned away from the sun take the colour of the sky | cheap while the sky stands still |
| Black wherever no lamp shines; a red wall leaves no red on the floor | bounced light, global illumination | "Let the light bounce. Calculate it beforehand if lamps and walls do not move." | white floor beside a red wall is a little red | cheap beforehand, expensive live |
| Lamps, fire and screens look like yellow stickers | emissive material and bloom | "Make the lamp itself brighter than white, let only that glow, and put a real light beside it." | the lamp glows and lights the wall; white shirts, snow and text stay sharp. Too strong: the picture turns milky | medium |
| Sky, snow or lamps burn out to one white patch | tone mapping (film curve) and exposure | "Use a film curve and set the exposure for this place." Before you set lamps: it changes all of them | bright clouds and snow still have steps in them | cheap |

## Water and air

| what looks wrong | the word | ask for this | right when | cost |
|---|---|---|---|---|
| Open water is a grey plate | planar reflection for a flat lake, screen-space reflection for the rest; Fresnel | "Let the water mirror the shore, strongly at a flat angle and weakly when I look straight down." | a post in the water meets its mirror image at the waterline. Tilt the view until the post is outside: a screen-space reflection loses it | expensive, both: planar draws the scene again, screen-space costs more than ambient occlusion |
| Far hills are as dark and sharp as near ones | aerial perspective, distance fog | "The farther away, the paler and the closer to the colour of the sky." | three ridges, each paler than the one before; the near one has not changed | cheap |
| No beams from headlights or windows | volumetric light, volumetric fog | "Let the lamp light the air, thinly, narrow at the lamp and wider farther out." | you can still see what lies behind the beam; lamp off, beam gone. Too strong: white clouds in front of the lamp | medium to expensive |
| Wheels, feet and weather stir up nothing | particles | "Throw up small snow or dust only while something moves. It takes its light from the place and is gone after 1 to 2 seconds." | standing still: none. As bright as the ground beside it. Too strong: white balls | cheap when small, expensive when large see-through ones overlap |
| Rain, snow or dust lies over the whole picture like white scratches | lit particles | "Let the drops take their brightness from the lamps around them. Far from every lamp only a small rest from the sky is left." | many are seen beside a lamp, hardly any in a dark corner. Share of the picture covered by clear streaks, lamp against dark: 2.4 to 3.4 times in the look we repaired, 3.9 to 7.6 in the one that reads as rain | cheap to medium |

## Speed and motion

| what looks wrong | the word | ask for this | right when | cost |
|---|---|---|---|---|
| Fast feels slow | near things that rush past, field of view, then motion blur | "Put posts and bushes close to the road, widen the view a little with speed, and only then blur what rushes past, not my car." | ask somebody to guess the speed with and without. Car and road ahead stay sharp, at rest nothing is blurred, and the menu can turn it off | cheap, the blur medium |
| Edges crawl and shimmer when the camera moves | anti-aliasing | "Smooth the edges, judged in motion and not in a still picture." | move slowly past a fence: nothing crawls, and nothing fast drags a ghost behind it | cheap to medium |

## Colour, last

| what looks wrong | the word | ask for this | right when | cost |
|---|---|---|---|---|
| Everything is right, and it still looks like a game and not like a film | colour grading | "Last of all, push shadows and lights a little towards the colours of the target picture, one setting for each place." | `look.py` against the target: the largest differences shrink. White stays white, warning colours stay strong | cheap |

## 2D

| what looks wrong | the word | ask for this | right when | cost |
|---|---|---|---|---|
| The hero gets lost in front of the wall | value contrast (separation by brightness) | "Keep the background paler or darker than everything I play with, and weaker in colour." | turn a screenshot grey: you find the hero within a second | cheap |
| The background sticks to the level like wallpaper | parallax | "Split the background into 3 to 5 layers. The farther away, the slower it moves." | walk: the farthest layer moves least | cheap |
| Pixel art is blurred or shimmers | nearest-neighbour filtering, whole-number scaling | "Draw it without smoothing and enlarge it 2, 3 or 4 times, never 2.5 times." | enlarge a screenshot: all art pixels are squares of the same size | cheap |
| Figures look pasted on, as if from another game | one art style: light direction, line width, pixel size; ground shadow | "Same light direction, same line, same pixel size in every drawing, and a shadow under every figure." | put all figures in one row: none stands out | cheap |

## Checked in the documentation

Terms and limits, not the sizes:

- Godot: [reflections, ambient occlusion, glow, film curves, distance fog](https://docs.godotengine.org/en/stable/tutorials/3d/environment_and_post_processing.html), [relief maps, light inside materials, glowing materials](https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html), [soft and contact shadows](https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html), [bounced light and its cost](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/introduction_to_global_illumination.html), [the sky as a light](https://docs.godotengine.org/en/stable/classes/class_sky.html), [anti-aliasing](https://docs.godotengine.org/en/stable/tutorials/3d/3d_antialiasing.html), [see-through things that overlap](https://docs.godotengine.org/en/stable/tutorials/performance/gpu_optimization.html), [parallax](https://docs.godotengine.org/en/stable/tutorials/2d/2d_parallax.html), [whole-number scaling](https://docs.godotengine.org/en/stable/tutorials/rendering/multiple_resolutions.html)
- Unreal: [planar reflections](https://dev.epicgames.com/documentation/en-us/unreal-engine/planar-reflections-in-unreal-engine), [volumetric fog](https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-fog-in-unreal-engine)
- Unity: [motion blur](https://docs.unity.com/en-us/engine/6000.0/manual/post-processing-and-full-screen-effects/urp/effect-list/motion-blur), [colours of shadows and lights](https://docs.unity.com/en-us/engine/6000.0/manual/post-processing-and-full-screen-effects/urp/effect-list/shadows-midtones-highlights)
- three.js: [water that mirrors more at a flat angle](https://github.com/mrdoob/three.js/blob/dev/examples/jsm/objects/Water.js)

What these pages warn about:

- Ambient occlusion often works only on light from all sides, not in direct sun. There the real shadow has to do it.
- A glowing material often lights nothing around it. It needs a lamp beside it.
- Some motion blur knows only the movement of the camera, not of the things. To keep your own car sharp, ask for the kind that knows both.
- An unlit material ignores every lamp and looks brighter than the things around it. Check this first when rain or dust is too white.
- Not every engine or renderer has every effect. Ask first: "Does our renderer have this, and what replaces it if not?"

Our own advice, without a source: patches in the colour of the ground, the wider view with speed, colour last, the first and last 2D row, the request in the row about rain, and the column "right when". The numbers in the row about rain are our own measurement.
