# Lessons: houses and gardens from outside

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

A lawn: lesson 21 of [light.md](light.md). Lamps that lead through the dark: lesson 12 there. The first test of a place: lesson 5 of [lessons.md](lessons.md).

1. **Give a house its shape before its texture. A box with some height is seen at once.**
   Why: a house was finished inside, and its outer walls were plain boxes with a texture and painted dirt. The person who played took them for a beginner's work at first sight. (*seen* once) The first side has now been finished as a trial. Seen from the same camera, it reads as a house. (*seen* once, in test pictures; it is not in the game yet, and the owner has not judged it)
   Check: the order that we use now: first list from the pictures of a robot run which sides the player sees, and for how many seconds (ours look at the same corner for 31 of 63 s). Then base, ledges, recesses, coping, frames and pipes. A target picture is drawn over a screenshot from the player's own camera, and the grey shapes are laid over the same screenshot. One side is finished as a trial and shown as before, after and target, and only then the rest is built. Dirt lies only below edges, ledges and metal. What did most in our trial, in this order: openings with real depth (a recess of 18 to 20 cm, a frame, dark inside), ledges and bands that throw shadows, two kinds of plaster, one drainpipe in a corner. The same dirt everywhere reads as a texture.
2. **Hold every new ledge, pillar and canopy against the ways, the camera and the lamps.**
   Why: decoration without collision looks harmless, and the camera does not know it either, so it can dive into it. A canopy can shade the very lamp by which the player is led or seen. (by calculation, before anything was built)
   Check: our limits: where the player can walk up to a wall, nothing below 2.6 m stands out more than 11 cm, or it is solid for the camera alone. The canopy begins above 3.1 m. Test with the rounds of the guards too, not only with the player's way, and run the tests of the hiding places again. One case in the test has to fail: ours first called every canopy harmless, because its function for the free line ignored whatever had been added. (*seen* once)
3. **Leave out whatever promises something that the game does not keep.**
   Why: a target picture showed a box beside a locked door, a climbing plant and a pipe in the middle of a wall. In a game they say: open me, climb here. (a judgement, from the picture)
   Check: point at everything in the target picture that a player might try, and write down what happens then. If nothing happens, it moves into a corner or is left out.
4. **After a change of the ground, look at the whole way again, the way out too.**
   Why: new grass came into a garden, and the planted beds were bare earth from then on. It was noticed too late for that build, because only the way in had been looked at. (*seen* once)
   Check: pictures along the whole way in and out. A script lists every spot of ground that nothing covers. In front of an edge, where whole squares of lawn do not fit, stand single tufts, and between the plants of a bed beside a way there is grass.
5. **Let the model say where the dirt goes, and the material only draw it.**
   Why: extra UV sets of the wall hold four things: below an edge, damp, rust, repaired. So each streak begins below a real ledge. (*seen* once, in test pictures)
   Check: point at each streak: what does it come from? When a ledge moves, its streaks move along without any work on the material.
6. **Lay the new outside before the old wall as a thin skin without collision.**
   Why: a new wall 1 cm before the old one left everything solid as it was: 963 boxes before and after, and 1,746 points of the ways with 0 faults. So the tests of ways, cover and guards still count. (*measured* once, in the trial level)
   Check: count and compare the solid boxes before and after. What stands out farther than the skin goes through lesson 2.
7. **Give a hedge dark depth: many small leaves, a nearly black core, and lamps that throw shadows.**
   Why: a hedge looked like an even green block. The lamps near it threw no shadows, the core behind the leaves was painted leaf green, so no gap was dark, and the leaves were large and matt. (*seen* in the game, causes found in the files) With small single leaves, a core that is nearly black, and leaves that are darker the deeper they sit, it has depth. (*seen* once, in test pictures; what it costs has not been compared yet)
   Check: our hedge has 333,000 triangles as Nanite leaves. In the first try the leaves were too dark and too glossy, and at night they looked like white confetti. A green of 0.06 to 0.12 (linear) and a roughness of 0.35 to 0.6 were right. Light it from behind or from the side, as the player sees it: the edges glow and the near side stays dark. A lamp straight above makes it an even grey-green. Close a gap with more leaves, never with a box that shows from above, and leave the old shape in place, hidden, where the code uses it as cover.
