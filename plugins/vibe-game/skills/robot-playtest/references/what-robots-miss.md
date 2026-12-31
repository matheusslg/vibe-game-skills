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
   Why: a tool seemed to do nothing. The part of the game that decides what the tool hits was cut out of the source and compiled alone, in 13 s and without the engine. It answered for the robot's place and for seven places in which players might stand: from nearly all of these a player sees it work within 6 s, and the robot stood wrongly. (*simulated* once; the game agreed after the cure) At a door with two leaves the camera came as near as 21 cm to the head, because the hero had walked past the opening and come back backwards. "Only the robot does that" was our first verdict, and it was wrong. Each leaf had a prompt of its own, and the second press led the hero past the opening, a player just as well. (film *measured* once, the cause read in the code)
   Check: the same few lines with the robot's place and with several places of players. This is the quick answer to lesson 7 of [lessons.md](lessons.md), "suspect the robot". When only the robot fails, mend the robot, and write down from which places a player would fail too. Before you blame the robot, ask what the game does with a player who presses the same keys in the same order.
5. **Give a simulated walker a body everywhere, not only where you are looking.**
   Why: a walker was to test the camera at a door. It went through the walls behind that door and reported six faults that the game does not have. (*simulated* once)
   Check: draw its way over the plan once. A walker that comes out on the other side of a wall says nothing.
6. **After a cure look at each case that is left by itself, with its place and its smallest distance.**
   Why: after the cure for the camera at shut doors a counter still found 6 cases in one film. Two of them looked just like the old ones and had another cause: the camera of a scene, not the camera of the walk (lesson 18 of [play-camera.md](../../tune-game-feel/references/play-camera.md)). The other four were mild, and their cause is still open. (*measured* once, in one film)
   Check: a row for each case: second, place, which code had the camera. "Still 6" can mean that the cure has failed, or that a second fault looks the same. Only the rows tell which. Then play the same walk without the thing that you cured: four of our cases were there without it as well, so they belonged to something else. (*simulated* once)
7. **Give the owner one key that marks a fault while they play.**
   Why: until then faults were described from memory. One function now saves the picture, the place, the camera and the running step. (*seen* once: the robot pressed it and the files were there; no person has used it yet)
   Check: no menu and no text to write. A small sign says that it has worked. The folder is read before the next round begins.
8. **Ask of every new rule whether the robot plays in a way that lets it happen.**
   Why: a camera was to change its side when nobody aims. The robot held the key for aiming on its whole way. The film would have said "no effect". (found by reading, before the film)
   Check: write beside each rule what the player does at that moment, and let the robot do it once: stand still, look away, press nothing. States that no run reaches: lesson 10 of [checks.md](../../measure-first/references/checks.md). Rules with a memory need the player who stands: lesson 22 of [play-camera.md](../../tune-game-feel/references/play-camera.md).
9. **Let the log say which branch of a story ran, before you compare two films of it.**
   Why: two films that begin in the middle were to show two branches. Both showed the same one, because the second took over the choices that the first had saved. (*seen* once)
   Check: each start sets all choices that the scene reads. The two lists of spoken lines have to differ. The game writes the line itself, as in lesson 23 of [lessons.md](lessons.md).
10. **Let a step fail when it went on only because its time was up.**
    Why: a robot aimed its lamp at a thing for 40 s and lit it for 0.0 s. Then the limit of that step was over, and the log said PASS. (*measured* once)
    Check: the line has both numbers, what was reached and what was asked for (0.0 of 3.0 s), and its last word comes from them. Until it does, read the seconds and not the word. The same for a whole run: lesson 17 of [lessons.md](lessons.md).
11. **For everything that the log calls refused or late, ask after which choice of the player it is shown, and film that choice.**
    Why: a robot gives the same answers in every run. The log named a refused material on a thing that no picture of the whole mission showed, because it comes only after another choice. (*seen* once) The first test mode made for it never reached the thing either. (*seen* once)
    Check: run this check over the whole mission, never over a short piece. One mode of the robot for each answer, and the log says that the thing was really shown.
12. **Take still pictures from a list of places too, not only of what the robot looks at.**
    Why: a film of 80 s was to show two new people. The robot walked past and never looked at them. A list of camera places with still pictures from the running game showed them in a minute. (*seen* once)
    Check: one place for each new thing of the round, at the height of the player's camera. A picture in which the new thing cannot be seen proves nothing about it.
13. **Read when a line of the log is written before you count it.**
    Why: one line for each prompt was to prove that a door asks only once. The game writes that line only when the words change. The same words twice in a row are one line, so the count would have said "once" with the fault as well. (*seen* once, in the code)
    Check: look at the place in the code that writes the line. Try the count on a run that has the fault: it has to come out higher.
14. **After every cut lay five pictures side by side: the last one before it, then the first, second, third and sixth after it.**
    Why: at two pictures a second several films had been passed more than once. At the full rate, with a tool that finds the cuts, the same films showed four faults that last from one picture to a fifth of a second: an old pose, a head at its old place, a smeared picture, dots on a face. (*seen* once)
    Check: one row for each cut, on one sheet. That is the quick way to do what lesson 16 of [write-game-scenes](../../write-game-scenes/references/lessons.md) asks for. Causes and cures in Unreal: the [Unreal page](../../start-a-game/references/engines/unreal.md).
