---
name: build-game-assets
description: Use when a game needs objects, characters, vehicles, props, sprites, textures or animations - finding, generating, building in Blender or by script, importing or repairing them - or when a model looks broken, see-through, melted, floating, too big or too small, or slows the game down.
---

# Build game assets

An asset is finished when a script found nothing wrong with it **and** somebody has looked at it from every side at full size.

**Picture first, model second, always.** Whatever you build from scratch, a house, a room, a garment or a prop, gets a reference picture before its model is begun, and the person whose game it is has said yes to that picture. Without a target everybody stops at "good enough", and nobody can say what is missing. How to do it: step 1 of "Build from numbers".

## Choose the way

1. **A professional asset with a clear licence** for things everybody knows: trees, plants, people, everyday objects, ground. Write name, link, licence and date into `CREDITS.md` the moment it enters the project. Check that it supports your engine version *before* you plan with it.
2. **Build it by script** (Blender, or code) for everything that must fit your game: exact sizes, doors that open, your own style.
3. **Picture-to-3D generators** only as a sketch. Their models look melted from near and are often open or inside out. Rebuild or repair, never ship them raw.

## Build from numbers

Paths such as `scripts/...` start at this skill's folder.

1. **Reference picture.** No picture, no model.
   - Make a grey guide first, true to size: simple shapes, the game's camera, the real light. Have the image generator draw the picture **on it**. Size, camera and light then stay, and the model can follow the picture line by line. A free picture gives you a mood, not a plan.
   - The text says what each thing is and in what state (worn, wet, repaired), what must not move, and what must not appear.
   - Seen from more than one side? Front first, then the back with the front attached. For single parts ask for sheets: front, side, back and top, flat light, plain background, wide gaps.
   - A character gets two sheets, never one: the **body without a head** and the **head alone**. Recipe with a prompt for each: [references/character-sheets.md](references/character-sheets.md).
   - Show the person the picture **before** you build. A new picture takes minutes, a new model hours.
   - Write down what is **not** to be copied. Drawings invent things that cannot stand or work.
   - No image generator? Give the person the guide and the text. If they want the model without a picture, build it and say in your report that it has no approved target.
2. **All sizes next.** Look up the real size of the thing (a door, a chair, a cup) and write `parts.json`: each part with place, size and what holds it.
   `python3 scripts/parts.py parts.json` finds parts that float, stick into each other, stand outside or hang on nothing. Repair the numbers, not the model. This costs seconds; the same fault in a finished model costs an hour.
3. **Outline before detail.** Lay the bare shape over the picture. Stop when you are as close as the picture's own views agree with each other.
4. **Build**, then **check**: `python3 scripts/mesh.py model.glb` (needs numpy) reports inside-out surfaces, holes, faces wound against their neighbours and loose bits.
5. **Look**: six pictures (front, back, left, right, above, below), with the back of every face painted in a loud colour. No loud colour may show. Then once in the game beside a person, for size. Last, reference picture and result side by side, same camera, same distance, judged by somebody who did not build it.
6. **Budget**: triangles, material slots and texture size against the limit in the plan. Let the import script refuse what is over the limit.

Found one fault? Measure all things made the same way. "The others look right" is wrong surprisingly often.

## Often forgotten

- Pixels per metre: print it for each object beside the nearest distance the player gets to. One texture for many small things is usually too coarse.
- Collision shape as large as what you see, and walkable only where a person should walk (not on furniture).
- Leaves and cloth need two visible sides.
- Mirror a texture only if its pattern has no writing or grain.
- A new export that never reached the game: before every build compare the dates of source and imported copy, then the list and the content. Dates find old copies, not missing ones.

For people and animals: test clothes and hair **in every movement**, not standing still. Count skin showing through, then look, because a crumpled hem shows no skin. Measure the clips on the bare body first; arms that go through the body cannot be hidden by any jacket.

For 2D: same rules. One palette file, one grid, one outline width in pixels, and a script that reports sprites that break them.

## Mistakes others already made

Before you start, read the bold lines in [references/lessons.md](references/lessons.md) and use the checks of the two or three that apply. Sound has its own page: [references/sound.md](references/sound.md).
