# Lessons: robots, crashes, release

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

1. **Write every skip into the log and count it as a failure.**
   Why: "skip after 55 s" had hidden a room that nobody could enter. (*measured*)
   Check: skips in the last full run: 0, or each one explained.
2. **Count crashes over at least 20 starts, and test the counter first.**
   Why: 3 of 7 starts crashed on the first frame; after the repair 0 of 44. The counter itself had been wrong twice. (*measured*)
   Check: stop the game once by force; the counter must see it.
3. **Reach every cutscene once by playing the step before it.**
   Why: an ending was perfect in the film test and cut off for players, because the step before it had already started the next chapter. Another time a thing from an earlier scene was still alive and would have answered a command meant for a later one; only a reader of the code found it. (*seen*) It came back: somebody who was laid into a car stood beside it, but only where they had been lifted off a table before. One function ends both actions. The first had set the field "this is about the table", and the start of the second set every field except this one. With one line changed, the test that had been red was green at both places. (*measured* once)
   Check: play the last step before each scene; the scene runs its full length. What starts an action sets every field that its end reads. Test the same action once after each different action that can come before it.
4. **Start the game at every step, not only at the first.**
   Why: twenty perfect starts at step 0 said nothing about step 1. (*measured*) The other way round, a build had passed the film and the test of each step and a reviewer. The first run from the first step to the last, two times 13 minutes, never got on at two places. One was a fault of the robot. The other stopped players too: two people stood talking in a gateway and never moved for a car. (*measured* once) The next build passed its whole run, but that run had been started with two test switches that the player's shortcut does not have. Started from the copy as the player gets it, one of its three parts ended in a crash of the graphics card. (*measured* once; whether the switches have to do with it is not known)
   Check: one start for each step after each build, all ends clean, and one run through all steps before a person gets the build. The game refuses a step that it does not know: one start asked for a step of a later version, stood still and looked like a fault. Give the same choice to the people who test: a small file in which one picks the part to begin with. (new, nobody has used it yet) The last whole run starts the copied build itself, with the arguments of the player's shortcut and only what the robot needs beside them.
5. **Write one small test for each "what if the player ...", with pass or fail per point.**
   Why: robots that do the normal thing never leave the planned way. One such test had 8 points, and one of them could not fail. (*measured*)
   Check: break each point once and see it fail.
6. **Leave the game alone in its menu for three minutes in every round.**
   Why: an engine clears unused memory about every 60 s; a menu picture vanished and the game crashed. All robots had started to play after 5 s. (*measured*)
   Check: three idle minutes in menu and pause without a crash.
7. **Suspect the robot's position before you blame an action.**
   Why: the same action scored 58% from one fixed place and 0% from a bad one. Choosing among 24 places gave 94%. (*simulated*)
   Check: write down how much of each action takes effect.
8. **Try every route in a small simulation before a full build.**
   Why: 23 of 90 failed, all for one reason that a small simulation showed. After the repair 90 of 90 passed, each alone. (*simulated*)
   Check: all routes, then again with everything else moving. For example the rounds of the guards in a castle.
9. **Play the ending as the fastest possible player.**
   Why: a player who ran ended the level before a figure that the ending needs had arrived. (*measured*)
   Check: rush every last step; everyone who matters is there.
10. **Give one place the right to change steps of a mission.**
    Why: "change step" and "end mission" called each other without end: a crash for every player at the end of one mission. Only a reader of the code found it. (*measured*)
    Check: no circle between functions that change state; finish each mission once.
11. **Test keys and mouse apart from the robot, on the real screen.**
    Why: a robot that calls the game's functions never proves that the keyboard works. Blind key presses once answered a system question instead. (*seen*)
    Check: each key once, by hand, in the front window.
12. **Simulate whole games to set the difficulty.**
    Why: 300 whole games with a sensible player run without a screen, and the test fails when the difficulty leaves its band. (*measured*)
    Check: wins for each section inside the band you wrote down.
13. **Give players the release build, never the developer build.**
    Why: a developer build can open a network port, and the system asks the player about it at the first start. (*seen*)
    Check: the first start on a clean computer shows no system question.
14. **Protect the saved game from "New game" and from test switches.**
    Why: "New game" beside "Continue" erased progress without asking, and test options could write into the player's real save. (*seen*)
    Check: "New game" asks first; tests use their own file.
15. **List every prompt, and everybody whom a scene lays, seats or carries. Tick only what a test has asked or a film has shown.**
    Why: somebody who had been laid into a car stood beside it afterwards. An old film, three builds back, showed it already. Tests and films had passed, because nobody had asked "does this person lie?". And the most important prompt of a scene, which lives for one moment at the top of a movement, was in no film and no test: the robot was faster than the prompt. Someone who watched the films as a stranger noticed both. (*seen* once each; the cause of the first is in lesson 3)
    Check: one row for each prompt, with the film and the second in which it can be read; an empty row gets a film made on purpose. The robot writes one line whenever the state of such a person changes: lies, sits, is carried, stands. "Stands" where somebody has to lie is red; ours was red before the repair and green after it. Its first version spoke only while the person was fastened to the car, so it was silent exactly when that failed. The line comes at every change, not only in the good state.
16. **Let a passing test name the things it counted, not only how many.**
    Why: a test for closed roads passed with "2 streets were closed". Only one was: it had also counted a place that somebody had searched. With the rule switched off the same test was red, as it should be, so that run did not show the wrong count either. The repaired test names both streets. (*measured* once)
    Check: the line of a pass names each thing, so that somebody can compare it with a picture or a map.
17. **Let a robot say when only its own time limit ended the run.**
    Why: a robot that plays the silent player was reported as "stuck". Its limit was 320 s, and the scene takes 340 s for somebody who says nothing. It looked like a fault of the game. Another test had 60 s for six points and began behind 40 s of opening films: it reached one point. Without the films it reached all six. (*measured* once each) It came back: a recording meant for one moment spent 13 of its 17 s on an opening film and ended while the hero still stood 4 m from the car.
    Check: the last line is one of three: done, stuck with a reason, out of time with the limit. After "out of time" run it once with double the limit before you search for a fault. A short test switches off everything that comes before its own part. Find the moment in the log before you judge its film, and look up in the code who plays a movement before you tell others where to look for it. And let the robot know every rule that your simulated player knows.
18. **Switch off each rule alone and run its scene. Only "green with the rule, red without it, for its own reason" is a proof.**
    Why: eleven rules of one system were tried like this. Nine runs were red at once. Two gave no verdict at all, because the script stopped after 150 s and their scenes need 150 and 200 s; with more time both were red. And two of the eleven scenes had been red with the rule as well, so their red run without it proved nothing. After the repair all scenes passed in two full runs, and these two were red again without their rules. Only then all eleven were proven, nine of them in the build before. (*measured* once)
    Check: a table with one row for each rule: with it, without it, and the reason from the log. "No verdict" is a third result and never counts as red. For a fault whose cause nobody finds, build a switch that brings it about: all traffic lights of a town had stood still in one long run. With every light forced to red, the way out that was built for the player worked 5 times out of 5. (*measured* once; the cause is still not known) The limit of the script is longer than that of the longest scene.
19. **Let the robot's alarm ask whether it comes nearer to its goal, not whether it moves.**
    Why: a robot player pushed against a closed side of a room until the recording ended, and the log had no alarm. The alarm began again whenever the robot had moved 45 cm, and its own steps to the side did that. (*measured* once) The new alarm asks every 2.4 s for 45 cm of progress. It stayed silent on about 15,000 invented ways. (*simulated*) In the first film with it a robot went to and fro at a corner: 18 alarms in 45 s, each with place and goal, and the cause was found from these lines. After the repair the same scene ran without one. (*measured* once each)
    Check: put a wall between robot and goal: the alarm comes within seconds. Then run it over the logs of good runs with corners and detours: it stays silent.
20. **Enter a new step of a mission in every place that knows steps, and quit once in the middle of it.**
    Why: a written change had forgotten two places. In one the tool would have left the player's hand in the middle of a stroke, in the other "Continue" would have jumped over the new part. A reader found both before the compile. A search for the name of a similar old step shows eight places in three files, but only one of the two: the list behind "Continue" uses numbers. (*measured* once, in the code)
    Check: search for the name and for the number of the old step. Then play the new step to its last moment, quit in the middle and continue: the same step, the same tool in the hand.
21. **After you make a limit tighter, run it along the robot's real path, not along an ideal line.**
    Why: a thing carried along an edge slipped from the hand at 280 cm beside it, and then at 120. That had been tested on a straight line. The walk map leads the robot round a corner 194 cm from the edge, so it lost the thing, took it again and lost it, until the recording ended. With 280 the same way round had done no harm. After the repair the robot goes straight along the edge while it holds the thing: in the next film all 4 of 4 edges were done, with 0 alarms instead of 18. (*measured* once each)
    Check: take the path from the log of a real run. The old limit passes on it, the new one fails: then the test knows the fault. Then ask by itself whether a player can have it too, because players do not use the walk map.
22. **Test the player who does nothing and the player who does not know the answer. A robot that knows it proves nothing about being understood.**
    Why: a simulated careful player got everything right in 98% of the runs of one scene. The first real person chose wrong 8 times out of 11 in it. Before that they were stuck: the game waited, and its only prompt appeared when one looked at a place outside the picture. No test had seen it, because the robot knows where to look. (*measured* once, one person)
    Check: in every step, let a player do nothing. A prompt has to be on the screen within 3 s (our own limit; this test is planned, not built). Then ask a person who has never seen the scene, after its first round: what are you doing here, and why? Before that person comes, let the robot save a picture every few seconds and one right after each new goal line. Somebody who did not build the mission reads them as a strip and writes for each part: where do I go, what do I do, why, how long is there nothing to do, where would I stop playing? Used once, on 19 minutes of play with a green log: in about ten minutes the reader, who knew the story but had not built the mission, found five places. A goal named a thing that was not in the room. The vehicle stood the wrong way round at the start of a pursuit (in part the robot's doing). A goal line stayed for 160 s after it was done. A key was offered for something the story forbids. A warning had no words. (*seen* once; repaired in the code, not seen again yet) The strip shows what nobody told the player. It cannot show where they get lost, because the robot knows the way.
23. **Keep the test of a special case red until the game itself writes that the case happened.**
    Why: a film was to show what happens when the player comes too late. The robot waits on purpose in one step only, and the run had been started one step after it. So the robot was in time, the film looked right, and it was passed. A reader of the code found it. Started one step earlier, the case ran for the first time, and two of its texts were wrong. (*seen* once)
    Check: the line is written where the case begins in the code, never where the switch is read, because a log repeats its own switches. `python3 scripts/playlog.py game.log --expect "<that line>"` is red without it. Run it once without the switch: it has to be red.
24. **Before a key that has two meanings, let the robot ask for the same state that the game asks for.**
    Why: the mouse wheel zooms while a camera is at the hero's eye, and at any other moment it changes the tool. The robot turned it while the camera was still on its way up. So the tools changed to and fro, one of them, a lamp, clicked more than a thousand times, and the robot never got on. (*measured* once)
    Check: list every key with more than one meaning. For each, the robot reads the condition from the game itself, not "I have pressed the other key before". A tool that changes more than a few times within one step is an alarm.
25. **Let a script walk through every order of choices, by the game's own rules, and compare the endings it reaches with those the game promises.**
    Why: in a talk about three people a second wrong answer was to lose a person for good. One of the three could never be lost, because there was only one wrong sentence for them. Only the list of all ways showed it. The same script proves that none of about 30,000 ways gets stuck, in seconds and without the engine. (*measured* once)
    Check: one row for each ending and each loss that a text, a hint or the plan promises, with the number of ways that lead there. A 0 is a fault, of the rules or of the promise. The script reads the rules and the data of the game itself, not a copy of them.
