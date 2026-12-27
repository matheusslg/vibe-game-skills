# Lessons: objects, people, world

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

Sound has its own page: [sound.md](sound.md).

## Objects

1. **Show each object alone from every side, with wrong-way faces painted in a loud colour.**
   Why: at about one second a picture, ten minutes found one object that faced backwards, one in pieces and seven that did not exist. (*measured*)
   Check: no loud colour, right way round, nothing missing, for every object in the list.
2. **Never ship a raw picture-to-3D model.**
   Why: smeared paint, cracked glass, lumpy clothes. Objects built by script with real sizes, or professional free models, looked better every time. (*seen*)
   Check: four sides and one close-up at full size, approved by eye.
3. **For things everybody knows by heart (people, hair, trees, everyday objects), look for a professional asset first.**
   Why: a person rejected objects, hair and trees by eye, one after the other within 11 hours. (*measured* once)
   Check: the asset list says for each of them: looked for, found or not, and why.
4. **Build from real sizes, and distrust the old placeholder box.**
   Why: a placeholder was 107 cm wide, but its parts, added up, need about 123. Another object hung 22 cm off its wall. Arithmetic found both. (*measured*)
   Check: compare each size with one real measurement before you model.
5. **Test that neighbouring faces agree, and look from below.**
   Why: small round objects passed "no holes, not inside out" and still had see-through bottoms: single caps were wound against their neighbours. (*measured*)
   Check: two faces run along their shared edge in opposite directions; 0 breaks.
6. **Measure all siblings when one has a fault.**
   Why: a part of one object was 46.5 cm too low. "The others look right" was wrong: of nine, one was off by 8 cm upwards and one by 6 cm downwards. (*measured*)
   Check: the same check runs over the whole family, one line each.
7. **Approve the bare shape before you cut details.**
   Why: an outline met its reference within 8 to 21 mm, while the reference's own views disagreed by 4 cm. More precision was pointless. (*measured*)
   Check: lay the outlines over each other; stop at the reference's own error.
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
12. **Keep one row for each asset: source, licence, and whether AI made it.**
    Why: stores ask about AI-made content that players see or hear, and free models carried brand names that had to be painted over. ([source](https://www.pcgamer.com/software/ai/steam-updates-ai-disclosure-form-to-specify-that-its-focused-on-ai-generated-content-that-is-consumed-by-players-not-efficiency-tools-used-behind-the-scenes/))
    Check: a script counts files without a row: 0.

## People

13. **Straighten the standing knee, and add up all lean angles.**
    Why: knees bent 26 to 30 degrees at mid-step, and leans of 6.6, 5 and 5 degrees from three sources added up: a zombie. After the repair the knee is at 11 degrees. (*measured*)
    Check: print the knee at mid-step and the total lean for each kind of walk.
14. **Aim the thing in the hand, not the wrist, and measure from the body part it touches.**
    Why: held things sat up to 15 cm off on other bodies, folded hands 4 to 11. Aimed from head or elbow: at most 1.6. (*measured*)
    Check: play each clip on every body and print the distance.
15. **Measure movement clips on the bare body before you make clothes.**
    Why: folded forearms ran 2.9 to 3.7 cm into each other, a walking hand 7 to 8 cm into the thigh. No cloth hides that. (*measured*)
    Check: print the deepest overlap of limbs for each clip; repair the clip first.
16. **Count skin seen through clothes in every pose, and then still look.**
    Why: the count fell from 337 pixels to 1, but it missed a crumpled hem in the sitting pose, because no skin showed there. (*measured*)
    Check: 24 views, 5 mm pixels, all real clips, and pictures at full size.

## World

17. **Ask the walk map for a way from the start to every room.**
    Why: every test that began inside a room passed, yet the doorways stood 2 m away from the rooms behind them. (*measured*)
    Check: the whole path and not a part of it, after each build of the map. For example to every cell of a castle.
18. **Choose fine walk-map cells for rooms.**
    Why: cells of 19 cm closed every opening up to about 1.10 m for a person of 35 cm radius; cells of 4.75 cm opened them. (*measured*)
    Check: the tile size is a whole number of cells, or gaps appear at every seam (10 cm in one case).
19. **Use named marks from the map file, never coordinates in the code of a level.**
    Why: every change of the map broke fixed positions. (*seen* several times)
    Check: after each change of the map, start every step once; it takes minutes.
20. **Prove that the player can get away from every place where a scene leaves them.**
    Why: one scene ended where only about half of the needed room was free. One place in 48 was a trap. (*measured*)
    Check: a script prints free and needed room for every such place. For example beside a sleeping dragon.
21. **Write every entrance into the map data, and treat standing obstacles as walls.**
    Why: 11 of 53 automatic path tests failed. With entrances and obstacles in the data, 298 of 300 arrived. (*simulated*)
    Check: enter and leave each area from three directions. For example the pens of a farm.
22. **Test scenery as obstacles, and keep it out of the way.**
    Why: nobody had noticed that some of it was not solid. The first full count found about 90 pieces too close to something and 144 that reached into a path. (*measured*)
    Check: write down the free space that each kind of path needs; a script reports what reaches into it.
23. **Scan the ground everywhere, along paths and at random.**
    Why: 35,875 random points and every path in short steps are done by a script after each build; eyes cannot do that. (*measured*)
    Check: 0 holes, and no step higher than the player can climb.
