# Lessons: houses and gardens from outside

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

A lawn: lesson 21 of [light.md](light.md). Lamps that lead through the dark: lesson 12 there. The first test of a place: lesson 5 of [lessons.md](lessons.md).

1. **Give a house its shape before its texture. A box with some height is seen at once.**
   Why: a house was finished inside, and its outer walls were plain boxes with a texture and painted dirt. The person who played took them for a beginner's work at first sight. (*seen* once)
   Check: the order that we use now: first list from the pictures of a robot run which sides the player sees, and for how many seconds (ours look at the same corner for 31 of 63 s). Then base, ledges, recesses, coping, frames and pipes. A target picture is drawn over a screenshot from the player's own camera, and the grey shapes are laid over the same screenshot. One side is finished as a trial and shown as before, after and target, and only then the rest is built. Dirt lies only below edges, ledges and metal. (the grey shapes are accepted, the finished side is not built yet)
2. **Hold every new ledge, pillar and canopy against the ways, the camera and the lamps.**
   Why: decoration without collision looks harmless, and the camera does not know it either, so it can dive into it. A canopy can shade the very lamp by which the player is led or seen. (by calculation, before anything was built)
   Check: our limits: where the player can walk up to a wall, nothing below 2.6 m stands out more than 11 cm, or it is solid for the camera alone. The canopy begins above 3.1 m. Test with the rounds of the guards too, not only with the player's way, and run the tests of the hiding places again. One case in the test has to fail: ours first called every canopy harmless, because its function for the free line ignored whatever had been added. (*seen* once)
3. **Leave out whatever promises something that the game does not keep.**
   Why: a target picture showed a box beside a locked door, a climbing plant and a pipe in the middle of a wall. In a game they say: open me, climb here. (a judgement, from the picture)
   Check: point at everything in the target picture that a player might try, and write down what happens then. If nothing happens, it moves into a corner or is left out.
4. **After a change of the ground, look at the whole way again, the way out too.**
   Why: new grass came into a garden, and the planted beds were bare earth from then on. It was noticed too late for that build, because only the way in had been looked at. (*seen* once)
   Check: pictures along the whole way in and out. A script lists every spot of ground that nothing covers. In front of an edge, where whole squares of lawn do not fit, stand single tufts, and between the plants of a bed beside a way there is grass.
