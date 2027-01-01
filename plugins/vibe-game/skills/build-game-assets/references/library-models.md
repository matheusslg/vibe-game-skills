# Lessons: models from a library: cleaning, baking, handing over

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

A bought or free model is good and still needs work before it stands in your game: other materials, lettering that has to go, one picture instead of five. Which model to take: lesson 4 of [lessons.md](lessons.md). This page is about what goes wrong afterwards. The names of settings are those of Blender.

1. **Name the new texture layout, and make it active right before you unwrap.**
   Why: joining several objects makes the old layout the active one again. The unwrap wrote over it, so the old pictures were read at the new places: a pattern that belongs to one part lay all over the model. (*seen* once)
   Check: the new layout is the active one in the line before the unwrap, and the script stops if it is not. Every old picture reads the old layout through a UV Map node with its name, because a picture without such a node follows `active_render`. Then look at the baked picture itself, not only at a preview of the model.
2. **Take lettering out of all the pictures of a surface: colour, normal and roughness.**
   Why: gone from the colour alone, letters come back as soon as light falls on them from the side. (a precaution from the files; we cleaned all three)
   Check: enlarge and brighten the result, and light it from the side. One number was left at the edge of our field and showed only there. Fill a dial with its own ground colour: filling it from its surroundings pulled the bright rim into it. (*seen* once each)
3. **Carry the model's own normals and its old texture layout through the work under other names, and remove them after the bake.**
   Why: whoever cuts, joins and unwraps loses the smooth look that the author made. (our way of working, *seen* once in a good result)
   Check: where you have changed the shape, drop the old normals: there they describe a surface that is gone.
4. **When a library model fails your own check, compare it with the untouched original before you repair it.**
   Why: our importer refused a finished model because of open edges. It had taken it for one of ours. Authors leave the hidden undersides of set-in parts open: the original had just as many open edges, and none of them could be seen. (*measured* once)
   Check: same number in the original, and none visible from the player's places: then a rule of its own for library models applies, written into the check and not only into somebody's head. More than in the original: the work has torn something.
5. **Run the real importer on a trial copy with just this one piece before you hand it over.**
   Why: the model of the lesson above looked right in every picture and would have stopped the import for everybody. The trial takes 10 s. (*measured* once)
   Check: the importer that everybody uses, not a copy of its rules.
6. **Run the full bake once, very small, before it goes into the queue.**
   Why: a script drew well in its quick preview and stopped in the bake at a name that did not exist, because that line runs only there. (*seen* once)
   Check: 64 pixels are enough. For the look, order only the near views that you will judge: four of 640 pixels took 280 s on two cores. (*measured* once)
7. **Before you change the size of a model, ask who is already fitting something to it.**
   Why: hands had been fitted to the original size. Keeping that size saved both sides a round. (*seen* once)
   Check: one line to everybody who works with the piece, before the change. Afterwards it costs a second fit.
8. **Paint in a loud colour first, to see where a paint really lies.**
   Why: a paint for the skin under the hair was laid on in bright blue. One look showed where it reached and where it did not. Only then was the natural colour chosen. (*seen* once)
   Check: one picture from each side with the loud colour, then the same pictures with the real one. The loud file gets a name of its own, so that it never goes into the game.
9. **Let the import stop when two materials have the same short name.**
   Why: two things had a material with the same name. The second one silently got the first one's, which had no permission for the way in which this piece is drawn (see the [Unreal page](../../start-a-game/references/engines/unreal.md)). It stood there plain grey for several builds. (*seen* once)
   Check: a list of all names with the file they come from. The same name with other content: stop. Names in general: lesson 10 of [patches.md](../../split-game-work/references/patches.md).
10. **Give a bake or an export a switch that leaves out the test pictures.**
    Why: the bake took 17 s, and the test pictures after it more than four minutes. The time limit stopped the job during the pictures, and the finished file was thrown away with them. (*measured* once)
    Check: the file is saved and fetched before the first picture begins. The pictures are a job of their own, with all pieces in the views in which one will see them.
11. **Ask from which side a file counts the height of a picture before you calculate with it.**
    Why: a .glb file counts from the top, Blender from the bottom. A mark with a top and a bottom was placed with these numbers, and without `1 - v` it would have stood on its head. (read in the file, before the picture was made)
    Check: print the numbers of one corner whose height you know.
12. **Work out how much of a surface loose things will cover before you look at them.**
    Why: small grains were strewn over a thing. At 75% they looked like one coat, at 39% like single grains. (*seen* once each, in trial pictures; the shares are worked out)
    Check: a short script with the same noise as the surface prints the covered share within a second. Write the share beside each picture that you accept.
