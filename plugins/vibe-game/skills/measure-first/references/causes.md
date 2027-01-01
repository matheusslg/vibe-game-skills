# Lessons: from a fault in a picture to its cause

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

A picture shows what is wrong and almost never why. This page is about the way in between. Which effect you see at all: lesson 9 of [lessons.md](lessons.md). When the cause stays hidden: lesson 24 there. Checks in general: [checks.md](checks.md).

1. **Rebuild the suspected case before you tell anybody the cause.**
   Why: a hedge stood flat grey in a film. "The small picture drops the leaves" fitted what one saw. Rebuilt at just that size, all the leaves were there. The game's own log had named the cause all the time: a material that the engine had refused. (*seen* once)
   Check: read the log of that very run first. Then build the suspected case alone, with the old version: the fault has to come. If it does not come, the explanation is wrong, however well it fits.
2. **A number that fits a formula is not a cause yet. Take that one thing away and look.**
   Why: grey hair looked golden at one place. The colour fitted the engine's formula for a rest of pigment. With the pigment at 0 the share of red to blue fell only from 3.6 to 3.2. (*measured* once) Then one film without the engine's new lamp system showed silver hair. With only the nearest lamp taken out of that system it was silver in the next film too. (*seen* once each) It came back: why does a camera look steeply down in the first picture after a film? With a tree trunk 38 cm thick behind the hero the replay gave the same picture as the film. (*simulated* once) But in the model the trunk is 20 cm thick. (*measured*) That explanation was wrong, and the question is still open.
   Check: one film or picture without the suspect, before anybody builds a cure. The cure then takes away the same thing and nothing else. Look up every number of an explanation where it is made, in the model or in the file, before you use it.
3. **When a change does not change the result, stop tuning it.**
   Why: two hands went into each other while they passed a thing. The timing was moved several times, and the hands went in just as deep. The way of the hand was wrong, not its time. (*simulated* once)
   Check: say before the trial which way the number should go. Two trials without an effect: look somewhere else. But first prove that the change arrived at all (lesson 2 of [lessons.md](lessons.md), lesson 4 of [checks.md](checks.md)), because numbers that are equal to the last decimal can mean that too.
4. **Before you blame the newest change, film the same moment with the old setting and with the new one.**
   Why: after a new setting for edges, dots stood on the faces in the first pictures behind a cut. Filmed again at ten pictures a second, they were in both films, for 0.1 to 0.2 s. (*measured* once) A blotch on a cheek was blamed on the same setting. An older film had it at the same moment. (*seen* once)
   Check: the log of each film proves which setting was on. Look into the build before this one as well, before you write "new". The untouched original beside each trial: lesson 23 of [lessons.md](lessons.md).
5. **Count the fault in each trial instead of judging it, and count the price too.**
   Why: slowly moving edges had small teeth. 81% of the unevenness of such an edge came back at one fixed distance. Four switches, one film each, left that at 80 to 83%. The fifth brought it down to 27%, and the teeth were gone. (*measured* once)
   Check: one switch for each film, as in lesson 23 of [lessons.md](lessons.md). Count the price in the same films: fine grain on the ground fell to 85% while the camera walked and stayed at 99 to 100% while it stood. (*measured* once, 19 places) Measure every place under a second switch too, one that should do nothing there. Otherwise you take the difference between two runs for an effect. Look what a spot really shows before you give it a name.
6. **Count the rows between the teeth of a jagged edge before you touch the model.**
   Why: the teeth came every 4 rows of the screen, on cloth and on skin alike. When the engine worked with a coarser picture inside, they came every 8 rows. So the way in which the picture is put together made them, not the mesh and not a shadow. (*measured* once; the setting for Unreal is on the [Unreal page](../../start-a-game/references/engines/unreal.md))
   Check: count on two different things, and with two sizes of the inner picture. The same number on both things, and another one with the other size: look at upscaling, blur and smoothing. A number that changes with the distance of the thing: look at the thing.
7. **Compare two colours only where they are equally bright.**
   Why: the curve of the camera makes dark spots more colourful, so a dark spot looks more golden than a bright one of the same paint. At equal brightness the hair was still 2 to 3 times as golden as the jacket in two of three pictures. So it was not the curve alone. (*measured* once)
   Check: take from both things only the pixels of one narrow band of brightness. "Black here, light grey there" is a question of light first: compare skin, cloth and pavement in both pictures. One coat had only walked under a street lamp. (*seen* once)
8. **When your trial place does not show the fault, write "not reproduced", and hand in no cure.**
   Why: a wrong colour of hair did not show in the workshop, and two guesses made there were wrong. It showed as soon as the lamp system of the game ran there too, and then the cause was plain: bare skin between the single hairs. (*seen* once) A second wrong colour on the same head, the one of lesson 2, did not show even in the game's own project. Nothing was changed until a film of the real scene had named its cause. (*seen* once)
   Check: bring the real things in one by one: the lamps and their system, the pose, the camera, the project. For the workshop in general: lesson 18 of [light.md](../../match-the-look/references/light.md).
9. **Read the time of each picture in the log before you write "the same" or "two seconds later".**
   Why: "somebody stands frozen in the middle of a step" was reported as a fault. The two pictures showed the same moment: the run saved one row of pictures every 5 s and another every 6 s, and they stood side by side in the numbering. (*seen* once)
   Check: a finding about two pictures carries the time of both. An average gap says nothing about one pair.
10. **Do not turn "no picture shows it" into "the film does not show it".**
    Why: in a list of 12 findings from pictures some seconds apart, 2 had to be withdrawn, 2 corrected, and 1 was not proven. "The head jumps" was an ordinary cut. (*seen* once) A thing that was called missing lay just outside the picture. (*seen* once)
    Check: read the list of the cuts in the log, or film the place again with two pictures a second, before you call something missing, frozen or a jump. Until then it is "not proven", and nobody repairs it. Two pictures a second still miss what lasts less than half a second: lesson 3 of [what-robots-miss.md](../../robot-playtest/references/what-robots-miss.md). Compare the place of a missing thing in the data with the edge of the shot.
11. **Compare two test pictures only when they were taken in the same order after the same start.**
    Why: a script gave a stand-in another surface for one view, and the stand-in kept it for all the later ones. It looked as if a lamp suddenly shone through leaves. One more start without that view settled it. (*seen* once)
    Check: each view sets everything that it needs, or gets a start of its own. Test pictures after other work in the same start: lesson 10 of [lessons.md](lessons.md).
12. **To prove which thing is in the picture, take the same picture without it.**
    Why: something black hung before the lens. The place of the camera, guessed from the way of the hero, was 2 m wrong, twice. Worked out from the edges of three hedges whose places were known, it was right to 8 pixels. (*measured* once) Then one picture with the plant and one without it settled which plant it was. (*seen* once, in a trial place)
    Check: three upright edges are enough when you know the lens, the height and the tilt of the camera. Otherwise it takes five or six points: lesson 1 of [film-camera.md](../../write-game-scenes/references/film-camera.md).
13. **When somebody is in a new place without having moved, ask first whether the movement was there and nobody could see it.**
    Why: a hero stood at a wall and then was gone. The step behind a curtain had been played. But the figure was black before a black corner, the curtain never moved, and the camera went on showing the empty wall for 1.4 s. (*seen* once)
    Check: three questions before anybody makes a new clip: is there light on it, does what is touched move too, and does the cut come while the person is still moving?
14. **When several places show the same fault, read the log and the pictures of each one before you make one cure for all.**
    Why: at six places of one run the view turned once all the way round. Three of them came from an old way that the robot still followed, one from a goal right behind the hero, one from a decision to turn back, one from a look at a guard. (*seen* once) The first guess was another rule, the distance at which a corner of the way counts as reached. It turned out to matter in 6 of 8,000 cases, with the cure as well as without it. (*simulated*) It had been handed over as a guess, so it was tested and not repaired.
    Check: one row for each place: second, what the log says there, what the pictures show, cause. A cure is for the rows that share a cause. What is left after a cure: lesson 6 of [what-robots-miss.md](../../robot-playtest/references/what-robots-miss.md).
15. **Before you call a fault new because the old log has no line about it, count whether such lines existed then.**
    Why: a warning stood in the log of the new build and not in the old one, and the fault was nearly reported as new. The old log had no line of this kind for anybody, and the old pictures showed the same fault. (*seen* once)
    Check: count this kind of line in the whole old log first. 0 for everybody can mean that nobody asked yet. Then look at the same moment in the old pictures: lesson 4.
16. **Before you repair a fault that a checker names, list every place where it was ever named.**
    Why: a checker said that somebody's standing foot slides. One search through 190 logs found 17 such lines, and all of them lay on the same four steps. So the checker was wrong and not the movement. (*measured* once) This search said more than our two test stands.
    Check: one row for each line: log, second, person, place. When all lie at one place or on one kind of ground, look at the checker first. Then look at the picture of that second: lesson 22 of [what-robots-miss.md](../../robot-playtest/references/what-robots-miss.md). What was wrong here: lesson 8 of [stairs.md](../../tune-game-feel/references/stairs.md).
17. **Before you blame a scene for a fault that is named by its clip, search for everything that plays this clip.**
    Why: a line in the log was blamed on one action for days. It came from a shot that plays the same clip slowly, and its camera looks past the spot. (worked out from the list of shots and the place of the camera)
    Check: search the lists of films as well as the code for the name of the clip, and compare the second in the log with the list of shots.
