# Lessons: what a passed robot run does not tell you

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

A test robot plays the whole game and says "passed". This page is about faults that such a run goes through without a word. Robots, crashes and release: [lessons.md](lessons.md). Checks that stay green for the wrong reason: [checks.md](../../measure-first/references/checks.md).

1. **Let each tool of the robot report what it did by itself.**
   Why: a robot did one job with several tools. One of them achieved hardly anything for three builds. The step ended every time, because another tool finished the work, so nobody noticed. With the robot in a better place that tool alone brought the rest of the work from 39% down to 10. (*measured* over three builds and once after the cure, in the game)
   Check: one line for each tool: before, after, by this tool alone. Next to nothing is a failure of the run, not a number in the log. The limit and the comparison with the last release: lesson 19 of [checks.md](../../measure-first/references/checks.md).
2. **After you move anything that the robot works on, lay its numbers beside those of the build before.**
   Why: the spot on which the robot works was moved to the end of a table. The robot's rule for where to stand was older and had not been touched. From then on it stood where the table hid the spot, and nearly everything it did landed on the table. (*measured* once, in the logs of three builds)
   Check: for each thing that moved: which rule of the robot looks for it, or stands beside it? The rule asks for the line from the camera, because the player aims with the camera. Ours hangs 75 cm beside the tool: from the hands the way was free, and in the middle of the picture stood the table.
3. **Film one run of each release at the full picture rate, through every door.**
   Why: at shut doors the camera fell into the player's back for about 0.3 s: lesson 16 of [play-camera.md](../../tune-game-feel/references/play-camera.md). We looked at two pictures a second. By calculation such a fault falls between two of them in 4 of 10 cases, and otherwise it is one odd picture that nobody believes. (the fault was *seen* in several films, the share is calculated)
   Check: 30 pictures a second, one film, every door once, played slowly. Two pictures a second are enough for light, clothes and places, not for a camera.
4. **Before you change anything, ask the game's own code whether the robot or the game is at fault.**
   Why: a tool seemed to do nothing. The part of the game that decides what the tool hits was cut out of the source and compiled alone, in 13 s and without the engine. It answered for the robot's place and for seven places in which players might stand: from nearly all of these a player sees it work within 6 s, and the robot stood wrongly. (*simulated* once; the game agreed after the cure)
   Check: the same few lines with the robot's place and with several places of players. This is the quick answer to lesson 7 of [lessons.md](lessons.md), "suspect the robot". When only the robot fails, mend the robot, and write down from which places a player would fail too.
5. **Give a simulated walker a body everywhere, not only where you are looking.**
   Why: a walker was to test the camera at a door. It went through the walls behind that door and reported six faults that the game does not have. (*simulated* once)
   Check: draw its way over the plan once. A walker that comes out on the other side of a wall says nothing.
6. **After a cure look at each case that is left by itself, with its place and its smallest distance.**
   Why: after the cure for the camera at shut doors a counter still found 6 cases in one film. Two of them looked just like the old ones and had another cause: the camera of a scene, not the camera of the walk (lesson 18 of [play-camera.md](../../tune-game-feel/references/play-camera.md)). The other four were mild, and their cause is still open. (*measured* once, in one film)
   Check: a row for each case: second, place, which code had the camera. "Still 6" can mean that the cure has failed, or that a second fault looks the same. Only the rows tell which.
