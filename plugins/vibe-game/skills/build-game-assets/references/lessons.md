# Lessons: objects, people, world

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

Sound has its own page: [sound.md](sound.md).

## Objects

1. **Picture first, model second: have a reference picture made before you build anything from scratch.**
   Why: a wrapping was built from words. It met its written plan, and the owner saw at first sight that it would not hold. The picture was made only then. The next version was refused too: it had a picture, but had been compared with it only from near. (*seen* once) For three rooms and a coat the picture came first. A drawing took about one to two minutes (*measured*, times of the files), and the first one was accepted each time. One of the rooms is built so far; beside its picture, seen from the same camera, walls, furniture and shadows are in the same places. (*seen* once) The bare shape comes before details: an outline met its reference within 8 to 21 mm, while the reference's own views disagreed by 4 cm. More precision was pointless. (*measured*)
   Check: for everything you built yourself there is a picture older than the model, the owner's yes, and a list of what is not to be copied. Lay the outlines over each other and stop at the reference's own error. At the end picture and result side by side, same camera, same distance, judged by somebody who did not build it. How to get such a picture: lesson 24 in [match-the-look](../../match-the-look/references/lessons.md).
2. **Show each object alone from every side, with wrong-way faces painted in a loud colour.**
   Why: at about one second a picture, ten minutes found one object that faced backwards, one in pieces and seven that did not exist. (*measured*) A viewer can hide the fault: ours drew both sides of every surface, so a collar looked whole. The engine leaves out the back sides, and in the game there was a black hole. (*seen* once)
   Check: the viewer leaves out back sides where the game does. No loud colour, right way round, nothing missing, for every object in the list.
3. **Never ship a raw picture-to-3D model.**
   Why: smeared paint, cracked glass, lumpy clothes. Objects built by script with real sizes, or professional free models, looked better every time. (*seen*)
   Check: four sides and one close-up at full size, approved by eye. To prove that no raw one is left in the game, compare the exact number of triangles in the game's file with the finished source, for every suspect (ours: 19 of 19 equal). Names and dates do not prove it.
4. **Look for each object among your own finished ones first, then in the free professional libraries. Model yourself only what you found nowhere.**
   Why: a person rejected objects, hair and trees by eye, one after the other within 11 hours. It came back with a small floor part. Everything self-made that the player sees from less than 5 m was then looked at: models built from real sizes were mostly good, parts put together from plain boxes looked cheap. For 12 of these 15 weak kinds there was a free professional one, for 2 a partly fitting one, for 1 none. A finished, approved door had never been put into the game. (*measured*, came back) One free piece was only the bare shape, 86 KB; its pictures were a second file of 41 MB on the same page. (*seen* once)
   Check: the asset list says for each of them: looked for, found or not, why, licence, and whether the author must be named. Before you call a piece fetched, read the list of files on its page, and look at it at full size beside its neighbours.
5. **Build from real sizes, and distrust the old placeholder box.**
   Why: a placeholder was 107 cm wide, but its parts, added up, need about 123. Another object hung 22 cm off its wall. Arithmetic found both. (*measured*) Later a new holder of another shape would have covered four small things on the same table; a drawing showed it in time. (*seen*) On a soft cover guesses are worse: three of four flat things floated 1.3 to 2.1 cm above it. The first repair for a hand was wrong again by up to 7 cm, because it was measured with an older hand. (*measured* once, on the files) It came back when a shape only grew: a small thing that another scene sets down beside a cover sank into its new edge. All measured tests were green; the film, watched from beginning to end, showed it. (*seen* once) Three photographs stood on their edges on a desk, because their turning had been taken from another tool's test. A door leaf made for a frame was used without the frame and left a slit. (*seen* once each)
   Check: compare each size with one real measurement before you model. When one thing replaces another or grows, go through everything that lies on the same surface, and everything that any scene sets down there. On something soft, take the height from the finished cover, at its highest point over all movements, and use the hands that the game uses. Read the front and the zero point from the model itself. A flat thing on a desk passes three questions with its own size: over the edge, in the wood, face up?
6. **Test that neighbouring faces agree, and look from below.**
   Why: small round objects passed "no holes, not inside out" and still had see-through bottoms: single caps were wound against their neighbours. (*measured*)
   Check: two faces run along their shared edge in opposite directions; 0 breaks.
7. **Measure all siblings when one has a fault.**
   Why: a part of one object was 46.5 cm too low. "The others look right" was wrong: of nine, one was off by 8 cm upwards and one by 6 cm downwards. (*measured*)
   Check: the same check runs over the whole family, one line each.
8. **Measure texture pixels per metre before objects share one sheet.**
   Why: one 2048 sheet for 15 small objects was blurry and had to be split in three. Large objects at 120 to 163 pixels per metre looked soft from near. (*measured*)
   Check: print pixels per metre beside the nearest distance the player gets to.
9. **Repair converted textures by script: colour first, then fill the empty parts.**
   Why: converted models came out about a third darker and yellower. Black empty parts bled into the small copies used far away, as dashes along every seam. (*measured*)
   Check: the average colour matches the picture; no seam shows from far away.
10. **Mirror a texture only when its pattern is symmetric.**
    Why: a quarter of a symmetric pattern, mirrored, gave four times the sharpness from the same 2048 picture. Mirrored bark looked like carved letters. (*measured*)
    Check: look at the mirror line from one metre.
11. **Build trees at true size, with real leaf outlines and leaves seen from both sides.**
    Why: about half of all one-sided leaves vanish from any view. Low branches stretched 2.3 times looked coarse. (*measured*)
    Check: outline area against a scan from four sides (0.99 to 1.03 is possible); never scale a tree up.
12. **Keep one row for each asset: source, licence, whether AI made it, and whether its page forbids use with AI.**
    Why: stores ask about AI-made content that players see or hear, and free models carried brand names that had to be painted over. ([source](https://www.pcgamer.com/software/ai/steam-updates-ai-disclosure-form-to-specify-that-its-focused-on-ai-generated-content-that-is-consumed-by-players-not-efficiency-tools-used-behind-the-scenes/)) Some pages carry a mark such as "NoAI". We looked for it on new pieces only, and one that had it was already built in. (*seen* once)
    Check: a script counts files without a row: 0. A new column is filled for the old pieces too.

## People

13. **Straighten the standing knee, add up all lean angles, and measure the pose of somebody who only stands.**
    Why: knees bent 26 to 30 degrees at mid-step, and leans of 6.6, 5 and 5 degrees from three sources added up: a zombie. After the repair the knee is at 11 degrees. (*measured*) A standing pose written by hand had the hips 7.6 cm beside the middle and 8.5 degrees out of level. A person saw it at once: crooked. Corrected to 1.8 cm and 2 degrees. (*measured* in the clip; it stands upright in three places of the game)
    Check: print the knee at mid-step and the total lean for each kind of walk. For a standing clip: hips over the middle between the feet, and level, before it goes in. Take a recorded person where you can.
14. **Aim the thing in the hand, not the wrist, and measure from the body part it touches.**
    Why: held things sat up to 15 cm off on other bodies, folded hands 4 to 11. Aimed from head or elbow: at most 1.6. It came back: at the moment of a hit the end of the tool was 33 cm beside the other body, because the figure stood where its arm does not reach. A low camera hid it. (*measured*, came back) After the repair the script below was red in the first film, 5.1 cm. (*measured* once) The target had been taken from a body 14 cm taller than the one in the game. The mark is a place of its own: a tool that comes in tilted stops 12 to 19 cm deeper than the point where it goes through a cover, so a mark at the tool's end is wrong too. (*simulated* once, on the files) When a thing goes from one hand to another, fit it to the skin of both hands first and work both wrists out from it: it jumped 0.01 cm. An older check had reported 15 cm, because it used the standard skeleton and not the two real bodies. (*simulated* once)
    Check: play each clip on every body and print the distance, at a hit also from the end of the tool: `python3 scripts/tip.py hits.txt --limit 2 --expect <clip>` is red for a miss and for a clip that nobody measured. Give it the end of the tool and a point on the other body, both read in the game. Only then place drops, sounds and cameras, and put the mark on a cover where the tool crosses it, not where the tool ends.
15. **Measure movement clips on the bare body before you make clothes.**
    Why: folded forearms ran 2.9 to 3.7 cm into each other, a walking hand 7 to 8 cm into the thigh. No cloth hides that. (*measured*)
    Check: print the deepest overlap of limbs for each clip; repair the clip first.
16. **Count skin seen through clothes in every pose, and then still look.**
    Why: the count fell from 337 pixels to 1, but it missed a crumpled hem in the sitting pose, because no skin showed there. (*measured*) Eyes are wrong as well: the edge of a coat was called missing from pictures of one side. The front that lies on top hides its own edge from there; from the other side it was a clear line. Of three dark places called holes two were folds. (*seen* once) Trousers looked torn open when the knees parted, and there was no hole either. The legs touch at rest, so weights taken from the nearest skin had hung cloth of one leg on the other one. (*measured* once, on the files; the repaired pair has now been seen closed in one film) A sheet over the clothes passed 40 test cases, and in the game the sleeves stood in front of it. More than 60% of a sleeve hung on small twist and muscle joints that the body's own blueprint moves after the clip, and the test had left out just these. (*measured* once; the cure is on the [Unreal page](../../start-a-game/references/engines/unreal.md))
    Check: first list the joints on which a garment hangs, with their share, and ask of each one who moves it last. Then 24 views, 5 mm pixels, all real clips, and pictures at full size. Judge a garment in the pose and the light of its scene, from the side that its edge faces, and enlarge a dark place before you call it a hole. For trousers, print how much of each point hangs on the other leg, by its distance along the cloth from the middle line: 1 cm beside it 85% in the bad pair and at most 32 in three good ones, from 12 cm on 23% and at most 5. Take the worst point: the average was lower in the bad pair than in the repaired one.
17. **Let every movement clip pass a check of joint limits before it enters the game.**
    Why: a person called self-made movements weird, and nobody could say why. A script that needs 3 s turned every clip into joint angles: 116 of 133 failed, and those recorded from real people all passed. One cause for most: the tool put hand and foot in the right place and never turned upper arm and thigh round their own length, so a knee bent 164 degrees the wrong way. An hour and a half later 83 passed. (*measured* once, on the clips; few of the repaired ones have been seen in the game yet) Joints do not show the way of a hand: three clips passed, and in each a hand went 9 to 17 cm through the figure's own chest, on all 13 bodies, because the tool led it in a straight line. (*measured* once, on the clips)
    Check: clips recorded from real people pass, the clips the person disliked fail. First limits: knee or elbow bent backwards by 10 to 12 degrees, or sideways by 12 to 14. Healthy men bend the knee to 138 and the elbow to 145 ([source](https://archive.cdc.gov/www_cdc_gov/ncbddd/jointrom/index.html)). Also look for a joint that flips between two neighbouring frames: a first version wanted the fault in two frames in a row and missed a wrist in three clips. A second check compares the hand with the outline of trunk and thighs in every frame. Clips can pass one by one and look wrong together. For walking diagonally look first at two things: does the head stay with the camera while the body turns, and do the feet of the two mixed clips touch the ground at the same moment? (*seen* once, the repair is open)
18. **After you exchange a body, work out every number again that was fitted to the old one.**
    Why: a hero got a new body. Their clips came along, but not the numbers in the code that place things in the hand, so these stood 3 to 7 cm beside the fingers. The film had been looked at and its close-ups called excellent. A script that plays the clips on the new body and reads the numbers out of the code found eight places at once; with the new numbers it is green, and in the next film nothing floated beside the hand. (*measured* once) It knows only what somebody wrote into it: three more things were found later, one of them never drawn in the hand at all. (*seen* once)
    Check: list everything that the body holds, touches or carries, from the code and not from the film. Print the distance for each one on the new body: red with the old numbers, green with the new ones.

## World

19. **Ask the walk map for a way from the start to every room.**
    Why: every test that began inside a room passed, yet the doorways stood 2 m away from the rooms behind them. (*measured*) One door opened only 55 degrees: 47 cm free, the body needs 60. The wall looked right, but its simple collision box stood 7 cm in the opening. No picture and no walk had shown it, because both took doors for open. (*measured* once)
    Check: the whole path and not a part of it, after each build of the map. For example to every cell of a castle. Ask the game's own rule in the finished level how far each door opens: 30 s for all of them. When walls become boxes, project all four corners on the direction of the wall. The longer length round the average middle pushes the box into the next opening at every slanted corner.
20. **Choose fine walk-map cells for rooms.**
    Why: cells of 19 cm closed every opening up to about 1.10 m for a person of 35 cm radius; cells of 4.75 cm opened them. (*measured*)
    Check: the tile size is a whole number of cells, or gaps appear at every seam (10 cm in one case).
21. **Use named marks from the map file, never coordinates in the code of a level.**
    Why: every change of the map broke fixed positions. (*seen* several times) Names need marks too: a small map showed the name of the nearest road, and on large private grounds that was the wrong street. (*seen* once)
    Check: after each change of the map, start every step once; it takes minutes. Read the shown address at every place that has one.
22. **Prove that the player can get away from every place where a scene leaves them.**
    Why: one scene ended where only about half of the needed room was free. One place in 48 was a trap. (*measured*)
    Check: a script prints free and needed room for every such place. For example beside a sleeping dragon.
23. **Write every entrance into the map data, and treat standing obstacles as walls.**
    Why: 11 of 53 automatic path tests failed. With entrances and obstacles in the data, 298 of 300 arrived. (*simulated*) A walk map that is saved with the level also knows nothing of a wall put up while playing: a robot player pushed against one until the recording ended. (*seen* once) With one known point before and one behind each gap, 12 of 2,500 invented ways failed instead of 759. (*simulated* once)
    Check: enter and leave each area from three directions, and again when everything that can be put up stands. For example the pens of a farm. In a house with two storeys every place where one can stand upstairs has its own floor entry, the steps under a window too. Without it our game takes the player for being outdoors. (*seen* once in pictures, the repair not in the game yet)
24. **Test scenery as obstacles, and keep it out of the way.**
    Why: nobody had noticed that some of it was not solid. The first full count found about 90 pieces too close to something and 144 that reached into a path. (*measured*)
    Check: write down the free space that each kind of path needs; a script reports what reaches into it.
25. **Scan the ground everywhere, along paths and at random.**
    Why: 35,875 random points and every path in short steps are done by a script after each build; eyes cannot do that. (*measured*)
    Check: 0 holes, and no step higher than the player can climb.
