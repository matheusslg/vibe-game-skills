# Lessons: what a lamp says to the player

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

Is it on, does it show the way, does anybody see it? How strong, how large and in which colour: [light.md](light.md).

1. **Before you put a lamp to something black, look at the same thing in a picture from near by.**
   Why: a hedge stood in the picture as a black box, and it looked like missing light. From 6 m the same hedge had all its leaves. From 12 m on the engine had left the small leaves out to save work, and only the dark core remained. (*seen* once, in two pictures of the same hedge)
   Check: fine from near and black from afar: suspect the model for the distance first, and the light after it. With another setting for that model our hedge kept its leaves in the next film. (*seen* once) The dark core of lesson 7 of [outside.md](outside.md) is right from near, so check it from 12 m too. Look at every plant from about 6, 12 and 25 m, at the smallest picture size in which the game is judged. The setting for Unreal, and the shadow that it spoils from near, are on the [Unreal page](../../start-a-game/references/engines/unreal.md).
2. **Measure how much light reaches a dark surface before you change its paint.**
   Why: paving stones were given a lighter paint, and the picture went from 29 to 30 of 255. Hardly any light arrived there. (*measured* once)
   Check: put a white card on the spot. When the card is dark too, no paint will help.
3. **Hang a lamp that shows the way so that its light falls on the exit, not at the end of the corridor.**
   Why: the exit was in the side wall. A lamp at the far end leads past it, into a dead end. A lamp above the exit on the same wall lights the wall on the other side. (worked out on the plan) Hung opposite the exit it was good in the next film. (*seen* once)
   Check: opposite the exit and a little past it. Read on the plan where the way really goes before you follow a wish such as "a light at the end". Small lights along the way: lesson 12 of [light.md](light.md).
4. **Before you rely on a lamp as a signal, count from how many places it is seen.**
   Why: one lamp was the only warning. By calculation it was in 8 to 10% of the views from the places where the player works. Three lamps were in 42 to 46%. The wall that looked best on the plan was hidden by something that hangs in the room. (*simulated* once, not seen in the game yet)
   Check: all the places where the player really stands, the directions in which they look there, and everything that hangs in between. A sign that has to be noticed gets a sound as well. (a judgement)
5. **Look at a hanging lamp from below, from near and through every film camera: does it look as if it were on?**
   Why: somebody was lit by a lamp, and the lamp itself looked dead. There were two reasons. Its bulb had a material that fades near the camera, so that nothing hangs in the player's way, and it faded for the film camera too: a fifth of it was drawn. And the light itself hung 5 cm below the rim, so it never reached the inside of the shade. (*seen* once, causes found in the files)
   Check: when one part of a thing has an exception from fading, go through all its parts: the shade had one, the bulb had none. A pattern of dots in the enlarged picture gives the fading away. A small second light inside the shade makes it glow. (*seen* once, in the game)
6. **Hold the exposure fixed as long as somebody has to stay a dark outline.**
   Why: a dark ceiling came into the picture, the automatic exposure opened, and a figure that should have stayed a dark outline in front of a lamp became readable. (*seen* once) With a fixed exposure as long as the lamp is in the picture it stayed dark. (*seen* once, in the game)
   Check: look at the first picture after it too: it has to be as bright as before.
7. **When you match a trial to the game, use something that glows with a fixed number as your light meter.**
   Why: we assumed that the exposure of the game stood at its lowest limit. It was about 3 stops off, so the first numbers were far too weak. (*measured* once)
   Check: a bulb whose glow is a plain number, and several spots beside it, in both pictures. Everything else that has to agree: lesson 23 of [light.md](light.md).
8. **Close to a thing, let the light of a carried lamp come from before the chest.**
   Why: in front of a panel in a door frame the lamp hand stood in the leaf of the door. The game put the light back before the leaf and kept its direction, so it shone about 30 degrees past the panel: 0.0 s of light in 40 s. Now the light starts in front of the chest and points at the middle of the picture. This happens only while the player aims, and only when the hand is in a wall or the lamp would miss a thing nearer than 1.7 m. In the next film the panel had 3.0 s of light, from 96 cm. (*measured* once each, in films of a robot run)
   Check: the film proves one distance only. So let a replay go from 150 to 60 cm, over each shoulder and crouched too, and print whether the light meets the thing. The change takes 0.25 s so that nothing should jump; whether it does, only a film at the full rate shows. Look in the film for the shadow of the arm on the thing; ours showed none. Ours still fails for somebody who crouches 30 cm before a wall. (*simulated*) Farther away the lamp in the hand is right: lesson 11 of [play-camera.md](../../tune-game-feel/references/play-camera.md).
9. **Let the real value answer a yes or no, and use the softened one only for what one sees.**
   Why: "is the way of the light free?" was asked for a point that follows the view softly. When the view swept over an edge, that point lay behind the nearer wall for a moment, and the answer was no. The light would have left the hand and come back in ordinary rooms. (*simulated* once; how it was found: lesson 11 of [replays.md](../../measure-first/references/replays.md))
   Check: write down who reads each softened value. A question gets the hit of this very picture, and only the direction follows softly. Two pictures a second cannot show that a light never jumps for a moment: say so in the verdict, or film at the full rate (lesson 3 of [what-robots-miss.md](../../robot-playtest/references/what-robots-miss.md)).
10. **To find the lamp behind a dark patch on a wall, draw a line from the patch through the hero. The lamp lies on it.**
    Why: a black blot stood on the wall beside the hero. We worked out from the picture where camera and hero stood. Only one lamp lay on the line, so the blot was the hero's own shadow. The lamp that we had suspected hung behind the wall. Test pictures agreed: with the shadow of the first lamp off the blot was gone, with that of the other one off it stayed. (*seen* once, in a test level)
    Check: for a dark patch switch off the shadow of one lamp at a time and leave the lamp on, or the whole picture changes. For a glow it is the other way round, there the lamp itself goes off: lesson 22 of [light.md](light.md). When a thing and not the hero throws the shadow: lesson 19 there.
11. **Give a lamp that throws no shadow a short reach and no mirror shine (specular 0), and look into the room behind the wall.**
    Why: a wall does not stop such a lamp. Ours hangs 1.1 m before one and reaches 2.6 m, so its last and weakest 1.5 m still lie behind the wall. (the lamp was *seen* once in test pictures; the 1.5 m are worked out)
    Check: one picture from the room behind, with the lamp and without it: is there a patch of light that no lamp of that room explains?
12. **Near a small lamp measure the light every 5 cm, from the ankles up.**
    Why: a table of the light went in steps of 50 cm and began 30 cm above the floor. It said 4.1 lux at most. In steps of 5 cm, from 20 cm up, the ankles got 5.95. (*simulated* once) Light falls with the square of the distance: 20 cm from a small lamp it is 2.25 times as strong as 30 cm from it. The same with places: six points in a room said 2.24 lux at most, and a grid over the whole room and the full height of the hero said 3.46. (*simulated* once)
    Check: fine steps wherever a lamp hangs nearer than about 1 m, and the place of the highest value beside it.
13. **Ask of every lamp how near the player can get to it, and how bright they are there.**
    Why: a black jacket was creamy white in one picture of a garden at night. The hero had walked past a lamp without a body, and nothing had kept them away from it. The light of such a lamp grows without end when one comes nearer: ours gives 56 lux at 1 m and about 620 at 30 cm. (*seen* once, the numbers worked out) A look over the finished level found five more lamps like it. (*measured* once)
    Check: for every lamp: the smallest distance at which the body of the player fits beside it, and the light there. A wide picture never shows it, only somebody who walks past.
14. **Limit the light of such a lamp close up.**
    Why: a larger round source changed nothing in our sums, and a thin post round the lamp keeps the hero only some 20 cm away. (*simulated* once) So we switched off its natural fall with the square of the distance and gave it a curve that stops rising close to the lamp (in Unreal "Use Inverse Squared Falloff" off, and "Light Falloff Exponent"). Its strength means something else then and is fitted anew. One such lamp cannot copy the old look. Two at the same place can, a tight strong one and a wide weak one: within about a tenth of the old curve from 1.3 m on. (*simulated* once) In the next film the jacket stayed dark, and the garden looked as before. (*seen* once)
    Check: a small script fits the two against the old curve. When guards see by light, the distance at which they notice somebody stays nearly the same (ours went from 3.28 to 3.18 m), and the code that adds up the light has to know both kinds of lamp.
15. **Look which side of a body is lit before you name the lamp.**
    Why: the nearest lamp on the map was named first, and it was the wrong one. The light lay on the other side of the body. (*seen* once)
    Check: draw an arrow from the bright side outwards and see which lamps lie there. For a dark patch: lesson 10. In general: lesson 1 of [light.md](light.md).
16. **Put a body where the player stands before you judge a new place for a lamp.**
    Why: a lamp was moved nearer to a door, so that one could see it. By calculation the leaf got more than twice the light. In the trial picture it was black: the hero stood between the lamp and the leaf. The lamp went back. (*seen* once, in a trial place)
    Check: every trial picture of a lamp has the hero in it, where they stand while the player looks at this place, and the calculation has the body in it too. Whose shadow it is: lesson 10.
17. **When a place is too dark, try three strengths side by side and take the weakest that shows the way.**
    Why: at the foot of some stairs a picture measured 13 of 255. A new lamp with 2.0, 3.4 and 4.3 candela gave 33, 40 and 43. The lit place next to it has 32. So the weakest was enough, and with the strongest it no longer looked like night. (*measured* once, in trial pictures)
    Check: one row of pictures with the numbers under them, and the lit place next to it as the goal. One of the three should be too weak, or you do not know where the limit is; ours lacked that one. Do not read the strength of a lamp from the numbers of a picture file, they are not linear: lesson 6 of [light.md](light.md).
