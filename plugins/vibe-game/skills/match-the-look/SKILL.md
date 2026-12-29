---
name: match-the-look
description: Use when a game should look like a reference picture, film, painting or other game, when someone says it looks flat, fake, too dark, too clean, washed out or "not like the reference", when setting up light, colour, fog, exposure or post-processing, or when judging screenshots.
---

# Match the look

The eye says *that* something is wrong. The numbers say *what*, and in which order to repair it.

## The round

Paths such as `scripts/...` start at this skill's folder.

1. **Get a target.** One to five pictures of the look you want, without text or menus on them. No picture yet? Make or find one before you build a model or touch a light, and let the person say yes to it. For a place or a thing of your own have it drawn on a grey guide, true to size (step 1 of "Build from numbers" in `build-game-assets`). Two or three pictures of the same kind of place make the numbers far more reliable than one.
2. **Take your own pictures** of the same kind of place, from fixed cameras, always the same ones. Write the build number into the file name. Use the second picture after loading, not the first.
3. **Measure both.** `python3 scripts/look.py --target target1.png,target2.png shot1.png shot2.png` prints target, ours and the largest differences first. (Needs numpy and Pillow.)
4. **Look at the pictures at full size** and match each large difference with a cause you can see. Ignore what is under 15%.
5. **Repair in this order**, one step at a time, and measure after each. Replace placeholder models before any of it: a cone stays a cone under every effect.
   1. exposure (is automatic exposure opening up because a large part is dark?)
   2. lamps: how many, how strong, how large, what shape
   3. materials: roughness (matt or shiny), dirt, small detail
   4. fog and air
   5. colour grading, last and least

   Make every effect a switch in the running game: one walk or drive then shows the same place with and without it, and the same switch gives the cost (`ab.py` in `measure-first`). It also gives the gain: the mean difference between the two pictures, same camera, 0 to 100. In one film built in eight steps, light changed the picture by 17, fog by 14, the rain by 2. Drop what costs much and changes little. The mean says little about thin or moving things: judge those in motion. Too strong is a fault as well: stop where you just see the difference.

   Building a new place instead of repairing one? The picture first, then shapes, colour, dirt, wet or dry, light, fog, weather, finish. Judge the place before rain or snow goes on.

   Somebody sees what is wrong but has no word for it? [references/words.md](references/words.md) leads from what one sees to the word, the request, the check and the cost.
6. **Show before, after and target side by side**: `python3 scripts/sheet.py out.jpg 3 900 before.png after.png target.png`.

Never pull the global saturation or contrast slider to reach a number. It reaches it and kills the few strong colours that made the picture.

## What a number usually means

| difference | look here first |
|---|---|
| nearly black area too high | with people in the picture, measure the faces first: if they are bright enough, the light is missing behind the people or on the background, not on them. Otherwise too few weak fill lights, exposure, shadows without any bounced light |
| highlights too high | lamps too strong or too small, bloom, white materials |
| contrast right, still flat | light comes from everywhere: fewer, clearer light sources; a side light |
| no shadows under people and things | light source set too large; contact shadows off |
| colour strength too high | lamp colours too pure. Paler lamps keep the few strong colours strong |
| light parts too warm | all lights have one colour. Mix in cold ones, for example light from the sky |
| fine detail too low | clean, empty surfaces: dirt, cracks, patches, small loose things, edges |
| fine detail too high | noise, thin lines under 2 pixels, too sharp textures far away |

## Before you say it matches

- [ ] Every fixed camera, not only the best one.
- [ ] At full size, from near (1 m), middle (10 m) and far (50 m) for 3D, or at 1x, 2x and on the smallest screen for 2D.
- [ ] The brightest and the darkest place of the game, and day and night if both exist.
- [ ] In motion for ten seconds: flicker, crawling edges and popping never show in a picture.
- [ ] The cost: ms per picture before and after (`measure-first`).

## Mistakes others already made

Before you start, read the bold lines in [references/lessons.md](references/lessons.md) and use the checks of the two or three that apply.
