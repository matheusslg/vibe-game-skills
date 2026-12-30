# Lessons: a body that walks, turns and stops

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

Most of these numbers come from a small test stand outside the engine (lesson 1). Where the running game has confirmed one, it says so.

1. **Compile the game's own movement code into a small stand outside the engine, and send it over a fixed course.**
   Why: a course of 30 scenes with 11 limits brought a walk from 70 numbers over the limit to 49 and then to 28 in one night. The run before each change also showed two scenes that got worse at the same time. The stand agreed with the game nearly everywhere: the hips dipped 9.0 cm against 9.2. Where it had to use other clips than the game, it missed a foot that was drawn 11 to 22 cm along the ground, and showed twitches that the game did not have. (*measured*, stand and game side by side)
   Check: the same scenes before and after, and the report lists what got worse beside what got better, and which data were stand-ins. Use the body of the game, not the skeleton of the clips. Every direction is in the course, sideways and backwards too; add new scenes at the end, so that old runs can still be compared. Stand-in clips can be too tidy: shift them until they show the fault that a recording of the game shows.
2. **Judge every movement through the camera that the player has, and look before you count.**
   Why: a movement was judged from a camera farther away. Through the player's own camera the head dropped out of the picture, 27 to 39 cm down. Another time a strip of a few pictures showed a lunge and a snap that all numbers had passed. (*seen* once each)
   Check: a strip over the first half second after the key, from the player's camera. Print how far the head travels. When a picture shows a fault, write the number that would have caught it. Averages hide a twitch of one picture: search each bone for "fast in this picture, slow in the one before and in the one after".
3. **Play each movement with every first foot, and compare the worst try as well as the mean.**
   Why: which foot goes first is often chance. The same code gave 1 to 8 degrees in single runs, and a good mean hid one try in six in which a foot still slid 26 cm. A fault that seemed to move from scene to scene between two builds was one old fault behind this chance. (*simulated*)
   Check: several tries for each scene, with mean and worst. Before you blame the last change, run the same scenes without it, with both feet.
4. **Bring the standing foot down to the ground, and never let a foot in the air pull the hips.**
   Why: clips made on a body with lower hips left the standing foot 2 to 3 cm above the ground on another body. The check looked only at feet near the floor, so it was blind to a foot that hung above it. And one foot left behind in the air pulled the hips 20 cm down: a lunge that nobody had asked for. With the foot planted nearer, the hips dip 5 to 7 cm in the running game, before 17 to 20. (*measured* once)
   Check: print the height of each standing foot, not only how far it slides. A foot in the air does not count when the hips are lowered so that the legs reach. A held foot whose leg is more than about 6 cm too short takes a quick step (0.2 s) instead of holding on.
5. **Let a figure turn first and then go: hold back the push, do not slow the turn.**
   Why: a foot slid in a quick turn, so the turn was made slower, and the slide grew from 7 to 36 cm: the body already moved the new way while it still faced the old one. With only a fifth of the push until the figure faces its way, it glides backwards 10 cm instead of 36, for a delay of 0.2 s. Less friction and an earlier or faster corrective step did not help. (*simulated*)
   Check: measure the way travelled while the figure faces away from it; a table of foot slides does not show it. The rule asks where the figure wants to go (its input), not where it is moving, or it lets go too early. It also asks whether this figure turns to its way at all: ours slowed people who step aside without turning, and a passing car touched them. When it sets off, forget the direction of the last walk, or a step back begins as a step forwards.
6. **Blend by time, and limit how fast the hips may sink.**
   Why: a clip that comes in only to 60% at a fixed rate is there after 0.05 s and looks like a snap. In steady walking the hips sink at about 63 cm/s, with a clip that came in quickly at 140 to 180. A limit of 90 cured it and cost nothing. (*simulated*)
   Check: every blend has a time, not a rate. Limits and angles that jump are eased against the new wanted value, not only the old one, or one jump still gets through. Softer has a price: a turn that came in more slowly jerked less (1.9 to 1.3) and let the standing foot slide farther (3.8 to 5.2 cm). Write down both.
7. **Lay the feet of a recorded first or last step on the way that the game itself calculates.**
   Why: a recorded step fits only when its feet stand where the body of the game really is. A stop clip that froze on its last picture while it faded held a foot back. A slow, natural lift (under 2 cm for 0.15 s) counted as standing, so the foot was held 43 cm behind and landed 33 cm short. (*simulated*)
   Check: take the game's own law for speeding up and braking, work out where the body is at each moment, and put the feet there. One stop clip serves all speeds: enter it where the braking curve passes the present speed. It runs on through the fade. Toes and heel lift clearly and early. The walk after it begins where its own foot is at the same place; a guess gave a second, extra step. After a stop the foot that is farther out of place steps first.
8. **Measure at which moment each walking clip has its left foot farthest ahead, and shift the clips to agree.**
   Why: clips from different sources began their step a third of a step apart. Started or mixed at the same count, they dragged the feet. (*simulated*, not in the engine yet) An earlier try lined up the landings instead; it helped some directions and harmed others.
   Check: one number for each clip, measured once. Mix each pair and print the slide of the standing foot.
9. **When a value was held because it could not be read, move its reference along when it comes back.**
   Why: the direction of a foot was read from ankle to toes. On tiptoe that line stands upright, so the last direction was kept. When it could be read again, the foot lock took the correction for a turn of the body, and a held foot twisted 30 to 40 degrees in one picture. (*simulated*)
   Check: list the moments in which each value cannot be read. At the end of each one, nothing jumps.
10. **While a figure walks, let a clip for one hand move only the arm that holds the thing.**
    Why: a pose for a lamp in the hand lay over the whole upper body, and the figure walked like a statue on legs. The free hand swung 0 cm; with the pose on one arm only it swings 19, as much as without the lamp. (*simulated*) A thing in a closed fist points along the row of the knuckles. So a lamp that shines forwards belongs to a hanging arm; with the arm stretched out it can only look like a pistol.
    Check: print the swing of the free hand with and without the thing. Measure the angle between the thing and the row of the knuckles: ours was 80 degrees and is now 4 to 22. The arm turns with the look, or the thing twists out of the hand. Standing, the pose may have the whole upper body.
11. **When a crouching figure looks like a hump with hanging arms, measure the bend from hips to chest before you suspect the clothes.**
    Why: the recorded crouch itself was bent too far. A fixed turn back along the spine keeps all of the recorded movement. Between the standing and the walking clip the hips differed by 34 cm in height, so the figure popped up at every start. (*simulated*)
    Check: print the bend and the height of the hips for both clips side by side.
12. **Lead a hand into a pocket along its own length, from above, and measure the pocket on the finished clothes.**
    Why: a straight way from the outside went through the front of the pocket. The edge that a list named was buttoned shut on the finished model. (*seen* once each)
    Check: ask whoever made the garment for heights and edges, then find them again on the model. Where the cloth does not follow the hand in the game, the hand takes hold and stays, and shoulders and head do the pulling.
