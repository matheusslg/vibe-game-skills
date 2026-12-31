# Lessons: hands at work on doors, drawers and tables

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

Hands that hold, carry and pass a thing: [hands.md](hands.md). This page is about hands that work on something that stands somewhere, and about tools that come and go. Most of it was checked on files, in drawings and in test runs; little of it has been judged in the finished game yet.

1. **Measure the free space round the place that a hand will touch before you pose the hand.**
   Why: a clip for a hand that is made in an empty room does not know the furniture. A shapeless lump with a straight cut edge in a picture was a thing that stood inside a wall. (*seen* once)
   Check: what stands beside the place, and how far does it come out? That decides from which side the hand comes. Draw the picture again with door, frame and tool, not only with the body, and measure how deep the thing is in. Look at the way there as well as at the end: over a rim, not through it.
2. **Describe the grip on a small tool with about a dozen numbers, let a search narrow them down, and choose by eye.**
   Why: the numbers are the place of contact, the direction, the roll and the curl of the fingers. The search weighs the depth in the surroundings, the distance to the other hand and the limits of the joints. (*seen* once, in the workshop)
   Check: look at the best few and take none for its number alone. What such a search gets wrong: lessons 13 and 18 to 20 of [hands.md](hands.md).
3. **When code moves a hand along with a part that turns, test the whole range of the turn.**
   Why: both hands can meet at the end of it. (*seen* once)
   Check: go through the turn in small steps with both hands in the picture. Where they meet, let one of them wait.
4. **Keep a place that several clips reach for in one function, measured at the tip of the glove.**
   Why: after a character had got new hands, the old numbers put the fingers 5 cm into the wood in every one of these clips. Nobody had noticed, because the hand hid it. (*measured* once)
   Check: a new body or new hands: measure that function again. When the code names the same point, clip and number are one change: they go in together, and the test reads the number from the real line of the source.
5. **Show a tool when the hand is there, not when a time has passed.**
   Why: the code showed the tool at one moment and sent the hand to it after that, so for a moment the tool hung in the air. The poses before and after were both right. In a longer movement a clock would have left it there for 0.9 s; tied to the hand it was 0.16 s. (*simulated* once)
   Check: find the first picture in which the tool can be seen, and ask who is holding it.
6. **Let a thing in the hand vanish by itself when no action has asked for it for a few pictures.**
   Why: a thing that somebody has to switch off is forgotten on the side exits: a question, a film, a fade. (*seen* once)
   Check: leave the action through every exit, as in lesson 9 of [checks.md](../../measure-first/references/checks.md), and look at the hand afterwards. When several clips share one place for the thing, set its size back with every new thing, or the next one comes out too large. (a precaution, from the code)
7. **Let somebody who picks up several things stay down until the last one.**
   Why: five clips, in which each thing vanished under the hand, were replaced by one that stays down, with the real things going along in the hand (when to fasten them: lesson 8). (*seen* once, in the workshop)
   Check: every thing can be seen in the hand after its touch. Where one of them is let go on the way, slow the hand there, or the thing jumps.
8. **Let a thing lie still while the fingers close or open, and fasten it to the hand only after that.**
   Why: fastened to the wrist from the first touch, it sinks into the table while the fingers close. (*seen* once)
   Check: afterwards let it glide into its final place in the hand, in about 0.2 s, and only when the hand has room below it. Otherwise it swings through the table.
9. **Before you change a clip, find out who else plays it, and give them a copy of the old one.**
   Why: a second character used the same clip at another desk. The new reach would have put their face into a bag. (*seen* once, before the build)
   Check: search for the clip's name, and for clips that are built from it. The movement they share gets a function, each clip its own timing, and the other clip's file stays the same byte for byte. An exporter may treat names differently (holds, loops): export the copy of the old one again under its new name and compare it, and test every clip under its real name. For things in a map: lesson 16 of [patches.md](../../split-game-work/references/patches.md).
10. **Judge a clip at the moments at which the game pauses it, not at its end.**
    Why: an arm that crosses the face for 0.1 s in passing is fine. Where the game pauses, it hides the face for seconds. The first cure freed the face and pushed the thing into the other arm. (*seen* once each)
    Check: read the moments of the pause from the game's code, not from a second list. After a cure run the older checks of the same place too.
11. **Look for trembling by the shortest time between two turns, not by the number of turns.**
    Why: slow swelling looks alive and quick turning trembles, and a count of the turns does not tell them apart. (*seen* once)
    Check: print the shortest time between two changes of direction, with its moment in the clip.
12. **Work out the reach before you set the place of somebody who is to take a thing.**
    Why: a place at a table was 12 cm too far away for an arm of 53.5 cm. (*simulated* once, before anything was built)
    Check: two numbers decide: from the shoulder to the thing, against the length of the arm, and from the place to the edge of the furniture, against the radius of the collision body (ours 30 cm). When no place fits both, move the thing. The distance between two people: lesson 5 of [hands.md](hands.md). Too near is a fault as well: lesson 17 of [walking.md](../../tune-game-feel/references/walking.md). When no pose of the arm fits, move the feet before you bend the arm further: 8 cm nearer solved what no arm could. (*measured* once, on the files)
13. **Divide the way of the hand by the time that was asked for, before anybody builds the clip.**
    Why: an order asked for 60 cm in 0.4 s. That is snatching and not a calm movement, so one second more was agreed on at once. (worked out by hand, once)
    Check: do it for each part of the movement. 60 cm in 0.4 s are 150 cm/s, and in another scene a hand at 122 cm/s looked hurried (lesson 9 of [hands.md](hands.md)). These are two examples; we have no limit yet for what is calm. Ask before the clip exists, because words and cuts depend on its length.
14. **When somebody falls, faints or is laid down, empty the hands at one point in the code, the one through which all these ways run.**
    Why: somebody fell with a lit thing in the hand. It stayed in the limp hand and went on shining through the whole next scene, because the code that puts things away was skipped for people who lie. With the hand emptied where that state begins, the next film was right. (*seen* once each, in the game)
    Check: list every way into the state, a jump to a later part too, and look at both hands in the first picture after each. A thing that vanishes by itself (lesson 6) does not help here, when that code is skipped for people who lie.
15. **Work out the fingers at several tilts when a thing stays upright and the hand tilts.**
    Why: one grip was used for the whole movement, and the fingers went 2 cm into the thing. (*measured* once, on the files) Worked out at a few tilts, with a blend between them, they stay outside. (*measured* once, on the files)
    Check: print the depth of the fingers over the whole clip, as in lesson 3 of [hands.md](hands.md). On the way of a cup to the mouth the cup stays upright and the hand turns round it. For the engine that is one fixed place and two fixed turns of the hand, one for each end of the way, blended. (*measured* once, on the files)
16. **Close the thumb from its root, and open the hand along the way on which it closed.**
    Why: with only the two outer joints moving, the thumb went through the thing when the hand let go. Moved from its root, and on the same way back, it stays outside. (*seen* once, in the workshop)
    Check: play the letting go in slow steps and look at the thumb alone.
17. **Let an empty hand wait in front of the body as long as the body leans over a table.**
    Why: a hand that had just put something down was to hang at once, and it went through the edge of the table. (*seen* once, in the workshop)
    Check: the hand drops only when the body comes up. Move the hips back a little while the body leans, and look at the edge of the table in every picture between the two.
18. **Write down who carries what as a state of the scene, not in the rows of single lines.**
    Why: a scene is a list, and each spoken line has rows for what happens during it. When the player skips a line, its rows never run. So a thing that was to be picked up in such a row is never in the hand. (found by reading) Another thing was shown by the seconds of one clip. A second clip used the same thing and showed it only when it had already been put away. (*measured* once, on the files)
    Check: the state says who carries the thing, and it ends when the clip that puts it down takes over. Skip every line of the scene, and look at the hands afterwards. Whoever shows a thing by time asks for the name of the clip as well. Then look at the state after the end of the clip: when nothing plays, the time reads 0 again, and a thing that is shown "before second X" comes back. (*simulated* once, found before the build)
19. **When a thing goes from the hand to the table, show the one on the table a moment before the other one goes.**
    Why: both in one place for one picture cannot be seen. None for one picture flickers. (our own rule, 0.03 s, not seen in the game yet)
    Check: go through the change picture by picture, at a low picture rate too. In no picture is the thing missing. From hand to hand: lesson 15 of [hands.md](hands.md).
20. **Let a heavy thing hang from the shoulder, measured against the whole body and not against the chest.**
    Why: a heavy case was held in a layer of its own over the walk, as in lesson 23 of [hands.md](hands.md). The arm followed the chest, which turns with every step, like a stiff rod, and the case flew 35 cm to and fro. While the figure stood, it had looked perfect. Measured against the whole body the arm hangs still. (*simulated* once, with the engine's own code for mixing clips; not seen in the game yet)
    Check: test the layer over the real walk, not over a standing figure, and print how far the thing swings.
21. **Fit the fingers on the bare hand, add the thickness of the glove, and store the pose from which you began.**
    Why: that was about ten times as fast as a fit on the mesh of the glove. A fit that was made from one shape of the hand and laid over another was up to 1 cm off. (*measured* once each, on the files)
    Check: test the glove itself once at the end. The stored fit names its base pose, and a script refuses any other.
22. **Bring a hand with curled fingers in from the side, not from the front.**
    Why: curled fingers reach round the thing. From the front the finger tips are pulled through its back, and more distance in that direction made it worse. From the side they stay outside. (*measured* once, on the files; not seen in the game yet)
    Check: print the depth of the fingers on the whole way in and out. When a longer way does not help, change its direction.
23. **Take something flat off a smooth surface with the finger tips first.**
    Why: nobody gets a finger behind something that lies flat on a hard surface. From every place that was tried, the fingers went 3.6 cm into it. With the three steps below they stay outside. (*measured* once, on the files; not seen in the game yet)
    Check: press with the finger tips, draw it over the edge, then take it between thumb and forefinger.
24. **When two hands work close together, test each hand against the other one and against the thing.**
    Why: all checks were green, because each hand was tested only against the wall. The fingers of one hand were inside the roll that the other one held. (*seen* once, in the workshop)
    Check: a table with left hand, right hand, thing and surroundings: every pair has a smallest distance.
25. **When a clip gets a larger thing, look at the whole way of the thing and not only at the grip.**
    Why: a clip was made for something small. The larger thing fitted the fingers, and while it was put away one could see it going through the cloth. (*measured* once, on the files)
    Check: how much of it still stands out at the moment at which one sees it for the last time? Tell whoever places the camera from which side the hand hides it, or begin the picture later.
