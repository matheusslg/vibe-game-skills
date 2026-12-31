# Lessons: clothes and cloth

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

Skin that shows through, joints and weights: lessons 15 and 16 of [lessons.md](lessons.md). Folds, seams and pale cloth beside skin: lessons 21 to 23 of [match-the-look](../../match-the-look/references/lessons.md). Lessons 5 to 9 are about loose cloth, a towel and a bandage on a hand. They come from trials in the workshop. Of these only the bandage has been in a film of the game so far, on a hand it was not made for and in too little light to judge the cloth.

1. **Look at every garment in the deepest bend that its person makes, not only standing.**
   Why: a jacket looked right on a man who stood. Under it the shirt hung 4 to 6 cm off the small of the back. When he bent over a bag, that air came along, and his back puffed out like a pillow. (*seen* once, in the game) Taken in to 26 mm of air at the back and the sides, it had no hole in twelve poses and looked right in a picture from the engine; at 18 mm the trousers came through. (*seen* once, not in the game yet)
   Check: for each person the deepest bend, the highest arm and the widest step, as pictures. Measure an idea before you believe it: letting the back hang from hips and shoulder blades alone was to pull it tight, and 4 mm of air became 13, because the small of the back is hollow.
2. **Build nothing on a cloth simulation that has not come to rest, and do not take finer cloth for better cloth.**
   Why: a jacket of finer cloth, 4.3 mm from point to point, slid over itself at the elbow like a telescope. The numbers had said it: at the end it still moved at 52 mm a second. The coarser one, 6 mm, had been approved and ended at 5.6. (*measured* once)
   Check: print the speed at the end of the fall. Over about 10 mm a second it is not finished (our own limit). Look at one picture before pockets, buttons and paint go on.
3. **Draw the bare body in the same pose beside the dressed one.**
   Why: it shows at once whether the body or the cloth is at fault. (*seen* once) Fingertips came through the front of a jacket when somebody put the hands into the pockets, and with a second person too: that was the pose, not the cloth. (*seen* twice)
   Check: one such pair for each pose that looks wrong. Then look for the flaw in the version before: two that we took for new, a gap in a seam at the armpit and a waistband that came through, had been there all along.
4. **Look from the left and from the right, and take the "before" picture from what is in the game now.**
   Why: all our standard cameras stood at the person's left, so the right side needed a run of its own. The "before" picture of a shirt was 48 minutes older than the shirt and showed a fault that no longer existed. Grey patches between the laces of a shoe looked like bad light and were painted into its picture. (*seen* once each)
   Check: both sides on every sheet, with the time of the garment's file beside the time of the picture. A patch that stays the same under another lamp is paint.
5. **When cloth crumples like paper, look first at the distance that it keeps from itself.**
   Why: that distance was 7 mm, on a cloth with 9.5 mm from point to point. Changing the stiffness did not cure it. With 4 mm the same cloth fell softly. (*seen* once)
   Check: print both numbers side by side. Under half the distance between two points was right for us.
6. **Lay cloth that is pressed between two bodies between one smooth floor and one ceiling.**
   Why: a towel between two hands ran round the fingers in tunnels, while the number was fine: at its deepest point it was 1.1 mm inside. Every point had been pushed to the nearest skin, some of them sideways. Three tries with the real sleeve and a watch chain had failed. With one floor and one ceiling it took 12 s, without thin layers and without tears. (*seen* once)
   Check: the floor is the highest point of everything below, for each cell of 2.5 mm, with gaps closed and a limit for the slope. The ceiling is the underside of what presses. The cloth starts between them and falls on the floor only. Push cloth in one direction only. A sheet that falls over things starts as a loose tent over their tops, never flat through them, and a push carries the cloth around it along, or a fingertip leaves a round pit. Then look at the picture, not only at the number.
7. **Build a taut bandage from the outline of the body, without a simulation.**
   Why: cloth that is pulled tight follows the outer outline of a slanting cut through the hand and bridges the hollows. Layer on layer this took less than a second and had exactly the thickness that was wanted. (*seen* once)
   Check: agree on the greatest thickness for each place first (ours: 3 mm in the palm, where another hand lies) and print it. Real threads wander, swell and differ in tone: a first cloth passed every check and looked like graph paper. (*seen* once) A strip that hangs between two moving hands: lesson 11.
8. **Paint the damp. A number for wetness alone hardly shows on white cloth.**
   Why: it changed the brightness by 3%. (*measured* once, in the engine) Painted darker and greyer, with warm skin in the gaps, the same cloth read as damp.
   Check: one dry piece and one damp piece side by side, in the light of the scene.
9. **Make one finished piece for each state of a thing, and cut away what is hidden.**
   Why: so nothing of a lower layer can come through the upper one. A hand in four states, from the old bandage to the new one, read well in the engine. (*seen* once)
   Check: ask "does it go into any of the hands that touch it?", not "is it 7 mm above the skin?". The second one was our question, and it was the wrong one. List the moments before you order a movement: a strap or a cord that is a stiff model needs one shape for each moment. Otherwise a movement is ordered for which there is no shape. (*seen* once) Something that was modelled while it is worn, such as a taut strap, cannot be used loose. Order the second shape early. (*seen* once)
10. **When a garment arrives, look again at every clip in which a hand touches clothes.**
    Why: a hand in a pocket had been posed on the bare body. On the finished garment it went through the cloth 15 cm below the opening. (*measured* once, on the files)
    Check: find the line at which the skin goes through the cloth, and measure how far it lies from the nearest real opening. How deep a point lies says nothing: a hand that is properly inside is deep. Count only skin that one can see. To show that somebody reaches inside a jacket, the other hand holds its edge, thumb in front.
11. **Build cloth between two moving things from three parts: what lies already, what hangs free, and what is still on the roll.**
    Why: one flat piece between two moving points always looks like a board. It is straight, its end hangs loose, and its weave stretches. (*seen* once, in the workshop)
    Check: the free part leaves the surface in the direction of the surface. A row lies as soon as the other end is below the straight line that goes on from it, and it never stands up again. For a fixed clip no simulation is needed: one ready-made shape for each sixtieth of a second, picked by the time of the clip and loaded before it starts. Check the length of the weave against the length of the cloth.
12. **When a garment looks torn in one pose, draw that pose three times: bare shape, colour alone, relief alone.**
    Why: the shoulder of a jacket looked torn with the arm raised, and the shape was blamed from the film alone. The shape was smooth. The seam and the folds were painted, and there the leather is stretched 5 to 10 times. (*measured* once, on the files) The three drawings take 2 seconds.
    Check: the drawing in which the fault stays names the cause. Look first whether somebody has worked on this pose already: here the shape had been smoothed the day before, and that was a clue.
13. **Paint nothing sharp where a pose that the person really takes stretches the cloth more than about twice.**
    Why: a thread and hard folds were pulled along with the leather and looked like a tear. Painted calm in those places, the shoulder looked whole. (*seen* once, in a film of the game; "twice" is our own limit)
    Check: let a script take the raised, the bent and the stretched poses, measure for each piece of the surface how much longer it gets, and mark those places before anybody paints. Then look at the painted garment in the same poses.
14. **When a suit reads as one piece from afar, measure the shades of its parts before you touch the model.**
    Why: jacket, trousers and shirt looked like one piece of cloth. The model for the distance and the missing gap at the hem were suspected. The cause was the paint: all three had the same shade, 0.012 linear. (*measured* once, on the files)
    Check: one number for each part, side by side. Different shades and a soft painted shadow under the hem cured it without a new model: in the next film they read as suits. (*seen* once)
