# Lessons: the camera in films and talks

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

The basics (distance, faces, walls, wide pictures) are in lessons 4 to 10, 16 and 21 of [lessons.md](lessons.md).

1. **Draw a shot outside the engine before you ask for a film.**
   Why: the real models as grey shapes, seen through the game's own lens, take about a second a picture. Held against one picture of the game the tool was right within about 1 degree. (*measured* once) Two numbers had been wrong before: what lies between the black bars, and how much wider the picture is at 21:9 (ours: 1.344 times).
   Check: the tool first draws a picture that the game has already made. Only then believe it about a new one. It says what covers what and how large it is, nothing about light. Hold chin and top of the hair against the edge of the bars, not of the screen.
2. **Before you move a camera, find out what cuts the picture.**
   Why: it looked like the black bar and was the edge of a desk. Higher and farther back would have made it worse; lower was the cure. The end of a wall 1 m before the lens fills a third of the picture. (*simulated* once each)
   Check: switch off the suspects one by one in the drawing: bar, furniture, wall beside the lens. When a wall pushes the camera nearer, the lens opens too, or the hair is cut off. A person who is sent to a mark stops before it (ours 60 cm), so the camera aims at where they stop.
3. **Measure how long a talk stays between the same two cameras. The number of cuts says nothing.**
   Why: a talk had 18 cuts in 57 s and still felt like one picture, because they went to and fro between two cameras for 46 s. (*measured* once)
   Check: a script prints the longest such stretch for each talk. Three cures without a new word: the picture goes to what the words are about, the speaker walks under a cut, or the talk moves to a moment in which the player's hands are busy. A silence can belong to the player: show the next prompt as soon as the words are gone.
4. **Show the whole place first, and never a hand without its face.**
   Why: without the first nobody knows where they are, without the second nobody knows whose hand it is. (a judgement from watching our films) When a camera came near, it also showed that a hand did not touch the thing: one clip with one fixed spot had served five things for weeks, and a back had hidden it. (*seen* once)
   Check: every camera that comes near gets a look at the point where hand and thing meet. A black thing seen from its edge in front of black is an empty hand: give it a light edge.
5. **Show a thing that the player has to find close and clear at the moment they find it, before a task names it.**
   Why: a task asked for a photograph of something that could be recognised only later, on a second look. So the discovery was lost. (*seen* once, not tested with players)
   Check: show somebody the picture of that moment alone and ask what was found.
6. **When a scene hides somebody, let the next one show them again on purpose, and look at the empty seat.**
   Why: a person hidden for one film stayed hidden in the next. The command that hides also took a seated driver out of the car, so the car came home empty while the log said that all was in order. Another clean-up destroyed two people and made one of them again. (*seen* once each)
   Check: read the lines "hidden" and "shown" beside what each shot is to show. "Shown" also puts a person back into the seat. Each film with somebody in a vehicle has one picture of the inside. An error about a missing actor is a hole in the story, so search the log for it before you look at pictures. When the error has gone, look at the same picture again: ours was gone, and the seat was still empty.
7. **Give a film in which one car follows another four looks.**
   Why: one film of ten seconds had all four faults. (*seen* once)
   Check: each car on its own side of the road, by the road's middle line and not by eye; a distance that one believes; the lamps of the follower; and nothing (steam, rain, a post) over the car that the player has to remember.
8. **Keep a black screen with sound to about two seconds.**
   Why: after that it looks like a crash. (our judgement, not tested with players)
   Check: then show something that gives nothing away, for example the shut blind behind which the hero sits.
9. **When the hero looks through slats, tie the height of the eye to the look.**
   Why: at 16 cm two slats covered everything; at 8 cm one gap held a whole desk. The soft floating of the camera, 0.8 cm, is invisible in a room and moves slats 8 cm away by 6 degrees. (*simulated* once)
   Check: height of the eye = middle of the gap + tan(look down) x distance, so the gap stays in the middle of the picture. Things close to the lens get a smaller float.
