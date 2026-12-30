# Lessons: lamps, signs, wet ground and surfaces in the finished place

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

1. **For every bright patch in a picture, name the lamp. If you cannot, look for it.**
   Why: the light check of a garden knew only the lamps of its own house and said "dark". A street lamp outside stood higher than the wall and gave 13 lux in the hiding places, where 5 already meant "seen". It was found only because a picture showed a patch that no known lamp could make. (*measured* once)
   Check: the check reads the lamps of the whole level, not of one building. The cone of a lamp near a wall ends at the top of the wall: tilting its head is one number, and the road stays lit. Whoever moves a thing moves its lamp too.
2. **Before you add a sign or turn up a lamp, take away the wrong light that is brighter.**
   Why: players go to the brightest thing in view. A lamp behind a wall was brighter than the gate that was the way out, and "the gate is too weak" was really "the patch beside it is too bright". Later a landmark was freed from the tree in front of it, and now it outshone the lamp that leads the player. (*seen* once each, in pictures; not tested with players)
   Check: write "this lamp is the brightest thing from here" as a number that is measured after each round, for example the mean of the brightest 5% in fixed fields of one test picture. What draws the eye must also hold and answer: ours lit a stack of things that one could walk through.
3. **Look at a room in every state that the story gives it, and print the mean brightness of every test picture.**
   Why: one scene shut the blind and another put out the lamp. Each was harmless alone; together the most important moment was black: 0 to 2 of 255 for 25 s, before 20 to 25, while the screen asked the player to take things. The robot had walked through without trouble. (*measured* once)
   Check: lamp on, lamp out, blind open, blind shut. A script reads every picture in seconds and is red below your limit. When you add light, give it a source that one can see and that the story allows: a hidden lamp that makes a room readable contradicts a person who must not see something there.
4. **Make the letters of a neon sign nearly white, and keep the surface behind them dark.**
   Why: in the target picture the letters were almost white and only the glow around them was red. Ours looked salmon, so the tubes were made weaker, and nobody could read the word. The cause was a helper lamp 28 cm before the wall that bleached it. With much stronger tubes, that lamp very weak and its shine at 0, the word could be read, and the wet ground mirrored the tubes by itself. (*seen* once, in test pictures)
   Check: the brightest 5% of the letters against the middle of the wall, in the target and in yours. When a neon line looks white and flat, measure the surface two pixels beside it first: ours was three times as bright as in the target. Give the board its own darker paint before you touch the tube.
5. **Show a change beside the target and beside the picture that was accepted before, whole and with one difference only.**
   Why: in an enlarged part a sign looked red and fine; in the full view nobody could read it. A sheet called "only the paint differs" also showed an older wall, because one half came from an earlier run. (*seen* once each)
   Check: both halves come from the same run, or the sheet says what else differs. Things can go back without anybody noticing, so the picture that was accepted before is always there. Hide grey blocks that stand for the surroundings, or name them under the picture: a fresh eye sees them first and talks about them. Things put in for one test are invisible in every other view of that run.
6. **When a value is a matter of taste, make three versions in one run and measure them at the same spots as the target.**
   Why: three signs and two roof lines took 40 s together. One value for each run would have meant five turns in the queue. Of three lamp colours the first guess was nearest to the target; by eye a deeper orange would have been chosen. (*measured* once)
   Check: a row of pictures with the numbers under it. When a version changes nothing, the thing you changed is not the cause: write it down as open instead of turning it further.
7. **Work out a strange shine on wet ground before you test it.**
   Why: direction of the camera, height and direction of the moon or sun give the point in the picture where it is mirrored. It fell on the shine that nobody could explain. (*simulated* once; not confirmed yet by switching the moon off)
   Check: if the point lies on the shine, you have found it. A moon can outshine every lamp on wet ground: a large hidden lid high above, which only throws a shadow, shades one place and leaves the rest of the town its moon. A still puddle under a dark roof mirrors black and looks like a hole, so it does not lie where one looks first.
8. **Search the finished model by script for two surfaces in one plane.**
   Why: they flicker only in motion or from far away, and a single picture shows a dark stripe that seems to belong there. From one standing camera the dark share of one small area jumped: 0, 73, 48, 0, 84%. (*measured* once; that two surfaces in one plane were the cause there is likely, not proven)
   Check: group the triangles by plane and look for overlapping faces of different parts; it takes seconds and no engine. Look first where the floor of one part ends exactly at the wall of another. The cure is in the source: the slab ends a few centimetres inside the wall.
9. **Calculate painted light and dirt from the object itself, never from fixed places in the world.**
   Why: a surface had been right in the test scene, where the building stood at zero. Moved and turned into the game, its glass became brown boards, and no error came. (*seen* once)
   Check: look at every surface once in the place where it finally stands. The build stops when a surface with fixed numbers is not declared as such. A name says nothing either: "wood" was a jetty with moss, and it was on every skirting board of a house. Open the picture before it goes indoors.
10. **Judge a landmark from every place where the player needs it, not only from the view that was accepted.**
    Why: from the street where the player first looks for it, a tree covered half to two thirds of its lit part. (*simulated*, then *seen* in pictures)
    Check: points on the lit surface, a line from each place that matters, crowns of trees as simple ellipsoids: that gives the hidden share before anything is built. Then one picture from each place. Ask how much of the lit surface is seen, not whether one fixed point is: such a point breaks as soon as somebody rebuilds.
11. **Do not turn up a lamp that stands close to what it shows.**
    Why: stronger, it burns that thing out and does not reach farther for the eye. A lamp on a desk does not light the open drawer either, because the top shades it. (*seen* once, *simulated* once)
    Check: to catch the eye from far away, add a second light above it. Before you say "the lamp is on, so it is bright", draw the shadow of the edge.
