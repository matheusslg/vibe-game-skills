# Lessons: hands that hold, carry and touch somebody

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

Most of these come from clips that were checked on the files. In the running game we have seen a key and a note change hands, and both looked right. A bandage sank into the hand there, because another body stood in the picture (lesson 8). Aiming a thing in the hand and the limits of joints: lessons 14 and 17 of [lessons.md](lessons.md). A hand while the figure walks, at a pocket or at a handle: lessons 10, 12 and 17 of [walking.md](../../tune-game-feel/references/walking.md).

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
   Why: a hand at rest is not flat. The little finger hung 5 cm and the thumb 7 cm under the palm, in the way of what was to go round. The fingertips had been suspected first, and the wrong thing was changed. (*measured* once) On a table the same hand puts its fingertips into the wood. (*measured* once)
   Check: let the script print which bone hits which bone, not only that something hits. For a hand that lies flat on a table: stretch the fingers, tip the hand up by about 10 degrees and lay the thumb beside it.
5. **Choose the distance between two people by the length of their arms, before you pose them.**
   Why: 94 cm from middle to middle was right for passing a note. For work with both hands on somebody's hand it was 10 cm too far, with arms of 54 cm. 84 cm fitted. (*measured* once)
   Check: print the way from shoulder to wrist for both bodies, then choose. A pair that already fits, seen in a mirror, is a good beginning for the next pair: the palms lay right at once, and only the fingers had to be fitted again.
6. **Work out how a thing goes from hand to hand with the same maths as the engine.**
   Why: the preview blended each axis by itself and looked right. The lines of the game would have turned a note by 158 degrees in a tenth of a second. Blended as one rotation, the shorter way round and with the other face of the note up, it is 78, and the note simply falls over. (*simulated* with the game's real lines) In the game the note now falls into the open hand. (*seen* once) It came back within a clip: two directions of a hand were mixed number by number, and the palm turned over within one picture, at 2,300 degrees a second. (*measured* once)
   Check: cut the real lines out of the source, compile them behind small stand-ins, and compare the place of the thing with the place measured on the skin (ours: within 0.13 cm). The axes of a rotation are right-handed: let the script stop when their determinant is not +1, because a left-handed set gives a wrong rotation without any error. Print how fast each hand turns at every picture, not every tenth of a second.
7. **Say from where a hand hides a change, or cut away.**
   Why: a thing was to change its state while a hand covers it. Counted from ten directions, the hand covers it only from steeply above, from about 55 degrees on. (*measured* once)
   Check: count from the camera of the shot, as in lesson 10 of [film-camera.md](../../write-game-scenes/references/film-camera.md). Otherwise the thing changes at a cut: lesson 18 there.
8. **Fit the hands to the real thing as soon as it exists, and check that it is the right one.**
   Why: hands had been fitted to 3 mm of cloth that somebody had assumed. The finished piece was 7 mm thick and had a bow of 3 cm, and one finger stood 2 cm inside it. A first alarm about a sleeve was false: that garment belonged to an older body. (*measured* once) A sheet of paper came out of the workshop with a slight bend, so its corner looks 13 degrees another way than the sheet as a whole. Against a flat sheet every number had been right, and a finger stood 0.8 cm inside the real one. (*measured* once) The body belongs to the fit as well. In the first film from the game a bandage was sunk into the hand, and it looked like a fault of the model. An old stand-in with another hand stood there. The hand of the right person differs by at most 0.2 mm from the one that the bandage was made on. (*seen* once, then *measured*; the film with the right person is still to come)
   Check: the script stops when the garment does not lie round the arm. A search for a grip may only try what a hand can do: without limits the best number had the thumb on the wrong side. Take the direction of the surface at the very point that the finger touches. Before you repair a model that does not fit, ask which body stands in the picture.
9. **After the numbers, look at a strip of eight pictures a second.**
   Why: every limit was kept. The pictures showed that three small presses could not be seen at all, and that the other hand hurried, at 122 cm/s, just before the quiet moment that carries the scene. (*seen* once)
   Check: name each action and point at the pictures in which one sees it. Is there a calm way into the quiet moment? Ours now lifts the hand 2.8 cm between two presses. Look through the camera of the film as well: a gesture that was hidden from the front could be read well from there. (*seen* once)
10. **Let somebody who shows a thing hold it with the fingers in front and the thumb behind.**
    Why: a person holds up a sheet so that somebody else can read it. With the thumb in front the wrist would have to bend back by 87 degrees. (*measured* once, on the body of that person)
    Check: before you draw anything, let a small script try the thumb on both sides and print the bend of the wrist. No finger lies on a word that has to be read.
11. **Fit a thing at the face to the face first, and then the hand to the thing.**
    Why: a telephone receiver was laid on the ear and before the mouth, and only then the hand went round it. So the hand follows the head by itself. It lies slantwise round the handle: fingers forwards and up, thumb behind, elbow below the hand. A search that could put the elbow anywhere put it before the chest. (*measured* once, on the files)
    Check: print three distances: in the ear, off the cheek, before the mouth (ours: 0.3, 0.5 and 2.3 cm). When a cord or something else that is fixed has to meet the hand, tell its maker the middle place and how far the hand wanders. Shifting the weight moves a head by 1 to 3 cm; a small bend of the back against it left us 0.6.
12. **Keep the elbow low when somebody raises a hand to greet, and let a hand that waits move a little.**
    Why: with the elbow out to the side the wrist had to bend back by 60 to 70 degrees, and the greeting looked stiff. With the elbow down and the palm leaning a little forwards it is 35 to 45. (*measured* once, on the clip)
    Check: a raised hand that waits for an answer does not stand still: it sinks a little, is lifted again and goes to and fro once. That also asks "did you see me?" (a judgement, not seen in the game yet)
13. **Give a search for a comfortable arm the body as a limit, and let it look at the whole clip at once.**
    Why: a search that knew only the limits of the joints put the elbow into the chest. In a clip with many grips one fixed place for the elbow left 11 faults. A search for the shortest way through time, which adds up how far the joints are bent and how much changes from one moment to the next, left 1. (*measured* once, on the files)
    Check: print the distance from elbow and forearm to the trunk at every picture.
14. **Make each shape of the fingers for one grip, and begin every curl from the hand at rest.**
    Why: a shape was taken over from another grip. All numbers were good, and in the picture the forefinger pointed at the ceiling. (*seen* once) A helper that adds a curl to a pose had been tried on a hand that was half closed already, so its numbers were right only there and 4 cm off in the clip. (*measured* once)
    Check: for each finger that presses or holds: does its pad lie on the key or on the thing? A search for bones by the word "index" finds a toe as well.
15. **See that at every moment at least one hand has the thing.**
    Why: a check of single poses does not find the gap between two hands. And when somebody was to tear one piece off a strip, the first grip held just the piece that had to come off. (*seen* once, in the workshop)
    Check: one row over the whole clip: left, right, both or table, and no field is empty. On something small one hand holds the upper end and the other the lower. Before you draw "tears one off": which one, and which hand holds the rest? What hangs between two moving hands is placed after both bodies have moved, or it lags one picture behind.
16. **Give every line that somebody speaks with a thing in the hand an entry that keeps the clip.**
    Why: somebody showed a sheet and began to speak, and the sheet was gone. It was drawn only while its clip played, and the ordinary gesture for talking lay over that clip. (*seen* once, in the game)
    Check: a script goes through all lines: whoever holds something while speaking has an entry that names the clip. When the same line can also be said with empty hands, the entry asks for the state, and the line is not copied.
17. **When a clip can be stopped, ask what is in the air at that moment.**
    Why: a person at a desk stops now and then to listen. A sheet that was just falling would have hung in the air. (found by reading, before it was built)
    Check: list the stretches in which the clip must not stop (ours: four, each of 0.1 to 0.2 s). The stop waits until they are over.
