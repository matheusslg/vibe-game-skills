# Lessons: measuring and speed

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

1. **Take one trace before the second guess.**
   Why: three guesses at a stutter failed. One trace named the cause at once: a map was built again at every start, 4 s at 15 pictures per second. (*measured*)
   Check: the trace names a function and its milliseconds before you change anything.
2. **Prove that size and settings arrived before you compare anything.**
   Why: three tests of a setting looked the same, because the start script cut the option at a space. Another time saved settings had quietly overruled the picture size. (*measured*) A script had a height for each of 13 figures, and it never took effect: they came out 1 to 15 cm off, and nobody had noticed. (*measured* once) It came back: switches of an engine were set while the game ran and called useless. The engine ignores that for settings marked read-only, so such a test proves nothing. (*seen* once)
   Check: the log prints values, width, height and scale, read from the running game. Before you write "it made no difference", read the value back. For a figure or an object, measure the finished one and compare it with the number you asked for.
3. **Measure a cost inside one run, switching the thing on and off.**
   Why: two separate runs differed by 24 pictures per second in a room where nothing had changed. (*measured*)
   Check: switch every few seconds, change the order, print the uncertainty (95%); inside it, say nothing.
4. **Break something on purpose to prove that a check can fail.**
   Why: checks were run first on a copy with one planted error, and on files that people had already rejected. A check that passes these is worthless. (*seen*) Later 17 broken versions of one tool were tried, and its self-test caught all 17. (*measured* once) The other way round, a check ended as an error although nothing was wrong: in Python `sys.exit(bad > 0)` ends with 1 even for "no" when `bad` is a numpy value. (*measured*)
   Check: the planted fault is reported, known bad files fail, a good file passes, and the exit code says the same as the text (`sys.exit(int(bad > 0))`). A new feature gets a switch, and its test has to fail while the feature is off.
5. **Look at test pictures at full size, and check that they differ.**
   Why: on small sheets, see-through parts and a floating background went unnoticed for hours. Seven pictures with seven names showed only two poses. (*measured*) A cure for a fault that lasts half a second was called confirmed from single enlarged pictures, and it was none. (*seen* once)
   Check: one written yes or no for each picture; a script finds identical ones. For a short fault, look at every picture of the first second after the event.
6. **Write build number and time into every test picture.**
   Why: a repair was judged on two pictures that came from the build before it. (*measured*)
   Check: the number in the picture is the build under test.
7. **Judge stutter on a real screen only.**
   Why: nothing paces a hidden window: the game ran 11 pictures ahead of the graphics card, then froze for 0.1 to 0.3 s. On the screen it was smooth. (*measured*)
   Check: repeat every stutter there before you search for it.
8. **Add a view in which the thing is absent, and average milliseconds.**
   Why: without such a control view you cannot tell a gain from noise. Averages of frame rates are wrong, and the first second after a jump measures the jump. (*seen*)
   Check: a difference counts only when it is clearly larger than the control's.
9. **Find out which effect you see before you repair it.**
   Why: what looked like one effect in the picture was a different one. (*seen*) Of four known freezes of a game only one was real. One was the robot saving its own photo, and two were the start of the game counted again, because the worst picture was counted from the first one on. (*measured* once, in old logs) A dark band over a blinking eye was put down to a detail level that the figure lacked. A figure that still had that level showed the same band, so nothing was rebuilt. (*seen* once) A hand stood beside its button. Where it would be with the suspected fault and where without it was calculated, and both drawn as dots over the picture of the film: one lay exactly on the hand. That took minutes and no engine. (*measured* once) Hair that stood beside a head was two faults that looked alike. A line that seemed useless was taken out in the same build in which a cure for one of them was tried, and it had held back the other. (*seen* once; by estimate it cost an hour) A calculation said that somebody who gets into a car stands outside again, for 7 pictures. It was written down before the film; the film showed 9. (*measured* once)
   Check: switch off or repair one feature at a time, with a film after each, or draw the places of both effects over the picture. Try a suspected cause on something that already has the cure. Before you measure, write down which pictures should show what, and what you will do for each possible result, "undecided" included.
10. **Judge pictures from the second start or the second picture.**
    Why: the first start after an import shows unfinished surfaces. A wall looked blank and was fine one picture later. (*measured*)
    Check: save two pictures some seconds apart, and after an import or a rebuild of materials play the scene in two starts; repair only what all of them show.
11. **Define the zero of a measurement before you trust its worst value.**
    Why: a worst foot slide of 100.9 cm/s was no slide: feet in the air had been counted as standing. Steady running measured 0.0. (*measured*) A limit was chosen by "67 cm, the reach of the arm", a number from an older job. In the code it was the length from the shoulder to the thing in the hand. Measured from the line on which the player walks, the hand holds up to 72 cm and is off at 82. (*simulated* once)
    Check: look at the moment that gave the worst value. Before a number decides something, look up in the code from where to where it is measured.
12. **Write the frame time beside every movement number.**
    Why: a test asked for fixed frames, the engine ignored it, and frames took about 41 ms, unevenly. The fault it found was not real. (*measured*) Another test gave each value the time of the picture after it. One long picture, made by the robot's own photo, turned 0.36 s into 0.76, and a movement that was right came out red. (*simulated* once, from the numbers in the log) It came back: a table of a profiler held in each row the length of the picture before, so a long picture was searched one too late.
    Check: the line reads, for example, "20.0 to 20.0 ms"; if not, throw the number away. Each value carries the time of the picture it was read from.
13. **Check a simulation against one sum by hand.**
    Why: the first two simulations were wrong, because the stand-in body had size zero. Later 1,805 by hand against 2,000 simulated confirmed a real fault. (*measured*)
    Check: one case by hand and one known from the game, before any conclusion.
14. **Treat a calculated strength as a first guess and scale it once.**
    Why: a lamp calculated at 4.5 gave half the effect and became 9. A distance estimated at 6 cm needed about 3. Voices planned 6 dB louder were 1. (*measured*)
    Check: one measurement in the game, then one correction.
15. **Say what a small sample can prove.**
    Why: a new rule changed a rare fault from 2 to 0 in six pairs of runs: too few to prove a cure. A second value, 602 to 599, did show that the rule costs nothing. (*measured*) Later a game crashed once in about 80 runs. One suspicion was tried 7,300 times in two runs without a crash and was dropped. But a few good runs after a change say nothing about so rare a fault. (*measured* once)
    Check: the count stands beside each claim. For a fault that comes once in n runs, about 3 times n runs without it are needed before you may say with 95% that it is gone: here 240. If you cannot make them, leave out the kind of work in which it happened, if speed and picture allow it, and write "not proven" beside it (see lesson 24).
16. **Write down the state of the test machine first.**
    Why: a freeze after a minute was the monitor waking up. Another program held 14.3 of 16 GB of video memory during a slow run (suspected, not proven). (*measured*)
    Check: print free video memory, power limit and state of the screen.
17. **Create only the copies the camera can need, and never all of them in one picture.**
    Why: 796 active copies became 34 to 44 on average and 108 at most, and none appeared in view close to the camera. (*simulated*) The longest picture at the start of a game took 0.78 s (middle of 135 starts). One part of it was 17 people made at once. (*measured* once, in old logs) A trace of one start named the rest: in the very first picture, 0.74 s long, five new bodies took 0.29 s and eleven materials 0.13; about 0.22 of the whole exist only in the editor. The window is drawn for the first time near its end, so nobody sees it. What a player sees are the next two pictures, 0.17 and 0.21 s. (*measured* once; making people two by two behind a short black is written, not run)
    Check: the same place gives the same object; nothing pops up in sight. For example the trees of a forest. The log names the longest picture after the start and how much was made in it.
18. **Let a check print what it left out, and fail when it measured nothing.**
    Why: a watcher for jumps of the camera reported 0 jumps, largest 0 cm, while the camera jumped into a table. It left out every jump marked as a cut, and the game marked the largest jumps as cuts by itself. (*measured*) Another check was started with a Python in which the checking tool was missing. It searched the output for bad lines, found none and let everything pass. A count of alarms in a log said 0, because the name of the file was empty. (*seen* once each) A script that shows the log cut every line after 260 characters, and half of a report about costs was gone. (*seen* once)
    Check: the last line names pictures counted, cases left out and the largest value; exactly 0 while the camera moves means that nothing was measured: fail. A check that breaks off half way says "broken off", never "0 problems". Switch the check off once: the run must turn red (ours did). A checker that cannot run counts as a no: try a new check with a good file, with a broken one, with a file that is missing or empty, and once without the tool. A script that shortens lines puts a mark where it cuts.
19. **Test a measuring tool against something it cannot have made itself, and test that something too.**
    Why: a tool finds the time of each spoken word in a recording. It was tried on voices from a program that knows from inside when it says each word: half of the words were right within 0.02 s, 90 of 100 within 0.04 s. But the program's own times were 0.05 s late, which only a third and simpler measurement showed, the loudness. (*measured* once) Another report said "hands on the ground: 0.00 cm". It had compared the new clip with the old one. Measured against the floor, one hand lay 3 to 5 cm inside it, in both clips and on every body. (*measured* once, on the files) A cover fitted the clothes under it perfectly and lay 3 to 5 cm off on the table: both had been bound to the same wrong skeleton. (*measured* once)
    Check: name the source of the truth beside the result. It is not the tool, not its author's guess, and not an earlier output of the tool: "unchanged" is not "right". Shift the truth by a known amount: the tool must see it.
20. **Let a tool that measures a model cut through its surfaces, not read its points.**
    Why: a new table had the same shape as the old one, but no points along its long edges. The tool read only points, and a cloth laid over that table came out wrong by up to 34 mm. It was noticed only because the numbers of somebody else did not fit. (*measured* once)
    Check: the same shape with many and with few points gives the same number. The tool stops when an edge that it needs is missing.
21. **Save test pictures without compression, and compress them after the run.**
    Why: a film of 1,850 single pictures took 400 s with .png and at most 140 s with .bmp, start of the game included. The engine (Unreal 5.9) packs each .png in the game's own thread. Meanwhile the graphics card idled at 210 MHz, which looked like a fault of the card and was none. (*measured* once each; whether the .png run waited a moment for its turn is not known)
    Check: the same short film both ways, with the time of each. The price is space on the disk until the film is made: by calculation 6 to 8 MB for each picture of 1920 x 1080, so 11 to 15 GB for 1,850 of them. The script that makes the film has to accept both endings.
22. **When you join single pictures to a film, keep their numbers and fill each gap with the picture before it.**
    Why: of 5,400 pictures 30 never arrived, in two films alike. The script numbered the rest anew, so the film became shorter than its sound: a voice came 0.1 s after its words on the screen near the beginning and 0.95 s after them at the end of three minutes. (*measured*, 63 lines in two films) The repair was tried with five small files, not on a long film yet.
    Check: the script prints how many gaps it has filled, and the film is as long as its last number says. Compare the first and the last spoken line with their words on the screen. Do not stretch the film by one factor: that hides that pictures are missing.
23. **Before each trial put everything back to the original, changed files too, and change one thing for each film.**
    Why: one fault of hair had two looks. With its physics on, the hair came half a second late; with the physics off, it stayed behind. One film was made with, the next without, and each "cure" was judged against the wrong picture. So causes were named and taken back several times in one night. With one switch for each film, six suspects were ruled out for good. (*seen* once)
    Check: a film of the untouched original lies beside each trial: the same seconds, the same camera. The name of a film says the one thing that is different. Before you try a switch in the code, compare the files of the thing itself with their originals.
24. **When the cause stays hidden after several clean tests, look for a way to build it that does not need the failing part, and write down that the cause is unknown.**
    Why: six suspects for hair that did not turn with the head were ruled out, one film each. Then the short hair was hung on the bone of the head instead of the skin, which it never had to follow, and in a film of the same scene the fault was gone. What fails inside the engine is still not known. (*seen* once)
    Check: ask what the failing part is needed for, and who can do without it. Whoever needs it keeps it and is looked at again. The note names what was ruled out, says "cause unknown", and says where the new way has not been tried.
25. **Look at the thing itself before you write "built" or "repaired". A note about it is not the thing.**
    Why: for two days the notes said that somebody's new head was built. What had been built was an old trial, never the head that a person had approved. Another note said that mouths move with the voice now. That was true for one person in the scene. Another still had the old head, on which the new clip had nothing to move, and spoke with shut lips. (*seen* once each)
    Check: the running game writes one line for each person or thing: which part it has, and the checksum of the source it came from. A report names only what stands in these lines. For a film it names who was looked at, and who was not in it.
