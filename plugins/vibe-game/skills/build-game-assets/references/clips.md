# Lessons: clips, hands and things in the running game

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

A clip that is right in the workshop can still be wrong on the screen, because the game does something after it, beside it or a picture later. How hands hold: [hands.md](hands.md). Hands at work: [tools.md](tools.md).

1. **Put every step that the engine applies after the clip into the test of the clip.**
   Why: a clip was measured on the person's own body, and all numbers were green. In the game the hand hung 3 to 5 cm beside the ear: near a face the engine moves hands once more, to suit heads of other sizes. (*measured* once, film against file)
   Check: list the steps between the clip and the screen, and put a small twin of each into the test. Then look for siblings: a script of 20 lines over all clips found about twenty more with the same offset, from 0.4 to 5 cm. (*measured* once)
2. **Correct such an offset in the very last step that writes the file.**
   Why: corrected earlier, the hand was moved again by a later step that smooths the clip, by almost a millimetre. (*measured* once)
   Check: measure in the finished file, as in lesson 1 of [hands.md](hands.md).
3. **After you correct a hand, look at the hand and its thing in the same picture.**
   Why: one correction went into seven clips. Six got better. In the seventh a bottle hung 5 to 8 cm above the fist, and the old clip had to come back. (*measured* once, in pictures of the game)
   Check: find out for each clip what places the thing: the hand, or a table of numbers of its own. In the second case that table is part of the change.
4. **Agree on numbers with whoever builds a model, before it is built.**
   Why: a gloved fist needed 10 cm of free depth behind a handle, and 7.5 had been planned. Found before the model was built, this cost nothing. (*measured* once, on the files) Hands can also be fitted before the model exists: against the numbers in the script that builds it. (*seen* once)
   Check: both sides write down their limits first: "10 cm behind the bar", "nothing sticks out at the back", "this knob stays free". Boxes stand for the large parts, a line with a radius for a cable. The finished file is then the last check, not the first.
5. **Let a moving thing and the hands on it use the same formula.**
   Why: two formulas that look alike drift apart in the middle of the movement, where nobody measures. (our own rule, tried on the files only)
   Check: the same line stands in the script of the clip and in the code of the game, and a test compares the two over the whole way. A hand that follows a thing in steady motion gets a key for every picture. With a few keys it swims beside it, because the joints turn in arcs between two keys. (*simulated* once, the reason is our explanation)
6. **Measure whether the pose of a clip comes one picture late. If it does, place a thing beside the hand by the time of the picture before.**
   Why: in our game the pose came to the screen one picture later than the clock of the clip said. A thing that is placed by the clock then runs ahead of the hand. (*measured* once)
   Check: film a fast movement at the full picture rate and measure the gap between hand and thing in each picture. It grows with the speed when the clocks differ. Repair only the place at which the thing runs ahead of the hand. Others may already allow for the delay, and a cure for all would put them wrong. (a precaution)
7. **After you move somebody nearer to a thing, look through the player's camera, not only at the hands.**
   Why: the hands were to touch what they work on, so the hero stepped to 46 cm from a see-through sheet. The camera stands 50 cm to the side, and in the same build the sheet had stopped being solid for it. So it stood just behind the sheet, and in 7 of 13 pictures one saw the hero through it. In the build before it was none. (*measured* once; the cause is calculated)
   Check: curtains, glass and nets are the traps, because no test for obstacles reports them. Our cure: at such a sheet the camera stays on the hero's side. In the next film the hero was clear to see while working, and only for a moment through a thin haze. (*seen* once)
8. **When a thing seems to float in a hand, lay your own drawing beside the picture of the game first.**
   Why: both showed the same, hand and thing 0.1 cm apart. So the code was right, and the grip was wrong: the thing stood along the fingers, balanced on their tips like a candle. Fingers can close only round something that lies across them. (*measured* once)
   Check: write down the angle between the thing and the fingers. In our new grip the thing lies 50 degrees across them, and in the next film it lay in the hand in every picture. (*seen* once) When the two pictures differ, check the angle of view of your drawing first (lesson 6 of [replays.md](../../measure-first/references/replays.md)), and then what comes after the clip: lessons 1, 3 and 6.
9. **Name the part of a thing that has to stay visible, and make it a goal of the fit.**
   Why: in one grip every finger touched the thing, and the test passed. From the camera of the film the hand hid it completely, and the person seemed to hold their own face. With "the upper half stays free" as a goal, thumb and two fingers hold the lower half, and in the next film the thing could be seen. (*seen* once) It came back: a telephone at the ear was fitted from a side view that no film has. Enough of the telephone could be seen, and it was sent back, because in the film the fingers stood at the corner of the mouth. From the cameras of the film the next hold hides nothing of the lips and shows 42 to 44% of the telephone. (*simulated* once, not seen in the game yet)
   Check: look through the camera of the film before you accept the numbers. In general: lesson 20 of [hands.md](hands.md). One row for each camera that will show it: what must not be hidden (the lips), what has to be seen (the thing), and the share of both.
10. **Lay a flat thing along the fingers when the space beside it has to stay free.**
    Why: fingers that lie across a flat thing stand about 3 cm over its far edge, and at the face that is the mouth. Along it they leave the space free. (*simulated* once)
    Check: for something round it is the other way round, there the fingers have to go across: lesson 8. Say which of the two you need before the search begins.
11. **Let the arm have a say from the first rough search for a grip.**
    Why: a perfect hand on a thing can need a wrist or an elbow that nobody has. The hand as one stiff piece was tried at 6,000 places in 15 s, with the bend of the elbow taken from the distance between wrist and shoulder. Only for the best 20 the whole arm was worked out. (*measured* once, on the computer)
    Check: elbow and wrist stand in the same table as the fingers, with the limits of a real arm. Say from which line you count an angle: "leans back 48 degrees" was counted from a line that leaned 11 itself.
12. **When a small thing goes from one hand to the other, let the giving hand slide to its free end first.**
    Why: two hands did not fit on it at the same height: 11% of their points lay inside each other. Now the giving hand slides up, a little open, the other one takes the rest, and the giving hand leaves sideways with the elbow out: 0%. (*simulated* once) In the next film it was good in every picture. (*seen* once)
    Check: look at every picture of the change, not at every tenth of a second. At each moment at least one hand has it: lesson 15 of [hands.md](hands.md).
13. **Count how much of a finger lies inside a thing, not only how deep it goes, and ask in a second way whether it is inside at all.**
    Why: the depth stops growing at half the thickness of a finger. One that sinks in and one that goes right through gave the same 0.8 to 1.0 cm. Asking the nearest surface which side one is on failed at the holes of a cut surface: 6 cm of false alarm at the armpit. A search that ignored everything deeper than 5 cm called "very deep" free, the case of lesson 4 of [measure-first](../../measure-first/references/lessons.md) once more. (*measured* once each, in our tools)
    Check: the share of points inside beside the depth. The second way: add up the solid angles of all triangles as seen from the point, with their sign, and divide by 4 pi. That is about 1 inside, about 0 outside, and something in between near a hole.
14. **Before a second person plays a clip, measure the hand on that person's own body, in their gloves.**
    Why: somebody shut a drawer, and the hand never reached it. The clip had been made for another body at another drawer and ended 7 to 10 cm short. The clip that opens the same drawer had the same fault. (*measured* once, on the files) With clips made on this body the hand lay on the drawer in the next film. (*seen* once)
    Check: for each clip a list of who plays it, and the distance from hand to thing for each of them. When one clip at a thing is wrong, measure all the others at that thing. Who else plays a clip: lesson 9 of [tools.md](tools.md). A new body for the same person: lesson 18 of [lessons.md](lessons.md).
