# Lessons: hands that hold, carry and touch somebody

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

All of these come from clips that were checked on the files. None has been seen in the running game yet. Aiming a thing in the hand and the limits of joints: lessons 14 and 17 of [lessons.md](lessons.md). A hand while the figure walks, at a pocket or at a handle: lessons 10, 12 and 17 of [walking.md](../../tune-game-feel/references/walking.md).

1. **Check the exported clip, the file that the game gets, not the one before it.**
   Why: the last step of an export makes joints comfortable. It had turned two moving hands by up to 8 cm, after every check of the contact had passed on the clip before that step. (*measured* once)
   Check: every check reads the exported file. Clips in which hands touch stand on a list that this step leaves alone, and a script compares the finished file with the clip, hand by hand.
2. **Hang the hand on the thing that it carries round something, not the thing on the hand.**
   Why: a hand led a roll of cloth round somebody's hand, and the fingers followed the forearm. The axis of the roll wandered 80 degrees through the hand, so no grip could ever fit. When hand and roll turned together round the axis of the roll, one grip fitted all the way. (*measured* once)
   Check: before you fit any finger, print how the axis lies in the hand at several moments.
3. **Lead a hand straight off a surface first and turn it after that. On the way in, the other way round.**
   Why: both end positions were perfect. On the way the fingers went 1 to 2 cm through the other hand, because the hand turned while it was still near. With a relaxed thumb a note went through the ball of the thumb of an open hand on its way down. (*measured* once each)
   Check: the distance from skin to skin every tenth of a second over the whole clip, not only at its two ends. The thumb of a hand that receives something points away from the palm.
4. **Open a resting hand before something goes round it.**
   Why: a hand at rest is not flat. The little finger hung 5 cm and the thumb 7 cm under the palm, in the way of what was to go round. The fingertips had been suspected first, and the wrong thing was changed. (*measured* once)
   Check: let the script print which bone hits which bone, not only that something hits.
5. **Choose the distance between two people by the length of their arms, before you pose them.**
   Why: 94 cm from middle to middle was right for passing a note. For work with both hands on somebody's hand it was 10 cm too far, with arms of 54 cm. 84 cm fitted. (*measured* once)
   Check: print the way from shoulder to wrist for both bodies, then choose. A pair that already fits, seen in a mirror, is a good beginning for the next pair: the palms lay right at once, and only the fingers had to be fitted again.
6. **Work out how a thing goes from hand to hand with the same maths as the engine.**
   Why: the preview blended each axis by itself and looked right. The lines of the game would have turned a note by 158 degrees in a tenth of a second. Blended as one rotation, the shorter way round and with the other face of the note up, it is 78, and the note simply falls over. (*simulated* with the game's real lines)
   Check: cut the real lines out of the source, compile them behind small stand-ins, and compare the place of the thing with the place measured on the skin (ours: within 0.13 cm). The axes of a rotation are right-handed: let the script stop when their determinant is not +1, because a left-handed set gives a wrong rotation without any error.
7. **Say from where a hand hides a change, or cut away.**
   Why: a thing was to change its state while a hand covers it. Counted from ten directions, the hand covers it only from steeply above, from about 55 degrees on. (*measured* once)
   Check: count from the camera of the shot, as in lesson 10 of [film-camera.md](../../write-game-scenes/references/film-camera.md). Otherwise the thing changes at a cut: lesson 18 there.
8. **Fit the hands to the real thing as soon as it exists, and check that it is the right one.**
   Why: hands had been fitted to 3 mm of cloth that somebody had assumed. The finished piece was 7 mm thick and had a bow of 3 cm, and one finger stood 2 cm inside it. A first alarm about a sleeve was false: that garment belonged to an older body. (*measured* once)
   Check: the script stops when the garment does not lie round the arm. A search for a grip may only try what a hand can do: without limits the best number had the thumb on the wrong side.
9. **After the numbers, look at a strip of eight pictures a second.**
   Why: every limit was kept. The pictures showed that three small presses could not be seen at all, and that the other hand hurried, at 122 cm/s, just before the quiet moment that carries the scene. (*seen* once)
   Check: name each action and point at the pictures in which one sees it. Is there a calm way into the quiet moment? Ours now lifts the hand 2.8 cm between two presses.
