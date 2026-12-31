# Lessons: what a lamp says to the player

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

Is it on, does it show the way, does anybody see it? How strong, how large and in which colour: [light.md](light.md).

1. **Before you put a lamp to something black, look at the same thing in a picture from near by.**
   Why: a hedge stood in the picture as a black box, and it looked like missing light. From 6 m the same hedge had all its leaves. From 12 m on the engine had left the small leaves out to save work, and only the dark core remained. (*seen* once, in two pictures of the same hedge)
   Check: fine from near and black from afar: suspect the model for the distance first, and the light after it. (our cure for it is still being tried) The dark core of lesson 7 of [outside.md](outside.md) is right from near, so check it from 12 m too. Look at every plant from about 6, 12 and 25 m, at the smallest picture size in which the game is judged. The setting for Unreal is on the [Unreal page](../../start-a-game/references/engines/unreal.md).
2. **Measure how much light reaches a dark surface before you change its paint.**
   Why: paving stones were given a lighter paint, and the picture went from 29 to 30 of 255. Hardly any light arrived there. (*measured* once)
   Check: put a white card on the spot. When the card is dark too, no paint will help.
3. **Hang a lamp that shows the way so that its light falls on the exit, not at the end of the corridor.**
   Why: the exit was in the side wall. A lamp at the far end leads past it, into a dead end. A lamp above the exit on the same wall lights the wall on the other side. (worked out on the plan; the new place is not seen in the game yet)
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
