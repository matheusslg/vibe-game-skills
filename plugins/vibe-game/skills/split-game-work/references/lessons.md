# Lessons: several agents, tools, pipeline

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

## Working together

1. **Name one owner for each file, and for how long.**
   Why: two helpers changed the same two lines within a minute. (*measured*)
   Check: each file in the brief has one name; only that one saves it.
2. **Give the whole change to a reader who did not write it.**
   Why: reading alone found one certain crash and 9 faults. Another review: 1 blocker, 13 faults and 12 gaps in the story, all with green tests. (*measured*) Before a person played, the reviewer was asked one last question: look at it as a stranger, may they play, yes or no? The answer was yes, with a list of what had not been checked. On that list stood a prompt that no film had shown, so it was filmed before the hand-over. (*seen* once) A repair cured what had been seen, and a second reader found the fault it had left behind. (*seen* once)
   Check: one review for each milestone; every finding is reproduced or rejected. A finding, and an order made from it, name what one sees and when, never the cure: lesson 14 of the page about [sound](../../build-game-assets/references/sound.md) shows why. The last answer is one word and a list "not checked". Give the reader of a repair the symptom, not the repair.
3. **Let one agent install, and only after reading all new messages.**
   Why: a map was installed against a newer "wait". The game read one half at once and the other only after import, so all robot runs were worthless. (*seen*)
   Check: a fresh "go" in the inbox, then compare every installed file by content.
4. **Bring back only the files a job names, from its own folder.**
   Why: a shared folder returned 2,422 files that belonged to others. Another copy put 87 old models back for 20 s. (*measured*, came back twice)
   Check: the list of returned files is the list you asked for.
5. **Deliver a change as a patch that applies fully or not at all.**
   Why: exact replacements that refuse a second run and a changed base went in cleanly for several rounds, while the owner went on working. A patch that replaced everything "from here to there" would have deleted three functions that somebody had added in between. (*seen*) A change that brought whole files put an old number back that an earlier one had repaired. (*measured* once, on a copy)
   Check: try it on a copy, run it twice; the second run is refused. Compare the names of all functions before and after: none is lost. Search each new name in the whole code: one of ours was already a local name in four files. When many changes come in together (we have 18), one script tries all of them in their order on a copy, before anything is compiled. A copy that has compiled is out of date as soon as the project changes: make it anew before you compare with it. So the compile that counts comes after the last change that is merged: changes that came in after the trial compile stopped the real one. (*seen* once) The copy holds every file that one of them reads: a good change was reported as broken because one file was missing there. The real one makes a backup, stops at the first that does not fit and says where the backup is. One exception to "refused": a repair that a later change can undo skips what is in already, so it can run again after that change. The checks of all repairs run at the end of the whole chain.
6. **Write decisions with their time into one shared file.**
   Why: three messages never reached a helper, who went on with work that had been dropped. One feature got two opposite orders. (*measured*)
   Check: when two orders disagree, stop and ask which is newer.
7. **Use a real lock for heavy jobs, always taken in the same order.**
   Why: a compile beside a model converter ran out of memory and killed both. Later a render held the lock for 7 minutes while it waited for itself. It came back: a script held the big lock and started itself again, so it asked for its turn a second time, and the next job stood in between. Nothing ran for 11 minutes. (*measured*, came back) A job on another computer was stopped on this one only. That freed the lock, but the program over there went on, and two heavy editors ran at once. (*seen* once)
   Check: own turn first, then the big lock, and no script that starts itself again inside a lock. To stop a job on another computer, end the program there, look whether it is gone, and only then free the lock. A lock file works only for those who ask the same file on the same computer.
8. **Keep background jobs under ten minutes, or wait for them.**
   Why: a "finished" message got lost and a helper sat idle for six hours. (*measured*)
   Check: ask for a sign of life after one silent hour.
9. **Keep heavy work off the computer that somebody is using.**
   Why: four helpers ran simulations and renders there until its owner could not work. (*measured*, came back) Later the person who plays got a copy of the game of their own (6 GB, copied in 16 s), so building the next version changes nothing for them, and a small watcher holds the lock for heavy jobs as long as they play. (*seen* once) A rule in words, "no long calculations here", was broken all the same: one helper ran five processes at once, and the owner noticed it. (*seen* once)
   Check: the brief says where heavy jobs run, and the rule has numbers. Ours: one process at the lowest priority, under 1 GB, under one minute. Better still is a script that refuses the rest; look at free disk space before you copy.
10. **Start heavy jobs on few cores; a temperature guard is only the second net.**
    Why: a processor went from 70 to 89 degrees in 5 s, too fast for any guard. (*measured*)
    Check: two to six cores for each job, a guard well below the limit.

## Tools and pipeline

11. **Build the smallest bench that shows the fault.**
    Why: a flat strip in an empty level took 15 s instead of 20 minutes, a picture without light 1 minute instead of 25. (*measured*)
    Check: one round takes under a minute before you start tuning.
12. **Fail the round on every "missing" line.**
    Why: 12 movement clips were written but never exported, so people stood stiff. Two doors were invisible for days. The log only whispered. Three spoken lines that the code calls had no words and no voice, and nothing said so. (*measured*, came back twice) Then a sheet of plastic, made for a new body with 72 bones, was hung on a skeleton without 52 of them. The importer wrote 52 warnings, put these parts on the root and went on, so the sheet stood 1.3 m up in the air over somebody who lay. Nobody had read the warnings. Hung on known bones it was 1 mm off, and in the next film it lay down. (*measured* once)
    Check: a script compares every name the code uses (clips, models, spoken lines) with what exists; 0 "missing" lines. An importer that meets a name it does not know counts it, writes an error and brings in nothing.
13. **Compare the dates of source and game copy before every build, then the list and the content too, and ship code and data with one command.**
    Why: three objects, and later four more, were in the game in older versions. A changed list was missing because only the code script had run. Then 47 voices of one scene were missing: they had been copied with their old dates, and the script took only what was newer than the last round. Dates find old copies, only a list finds missing ones. (*measured*, came back three times) Then a job on another computer ran a script from the day before: the result looked good and was the wrong person. And bringing a person into the game took four commands. One evening the fourth was forgotten, although it stood in the document: every clip of the main character was off, by up to 22 degrees at the hand. (*measured* once each) The source can be the old one too: a list in the workshop was older than the game's, and the script would have copied it over the newer one. A rehearsal on a copy of the project stopped there. (*seen* once)
    Check: no source newer than its copy, every file that the game names is there, and its checksum is that of the source; code and data print one version. A script that is about to replace a file of the game with a different, older one stops. Whatever starts a job on another computer sends the scripts itself, compares the checksums and otherwise says "NOT STARTED". Steps that belong together are one command, not a list in a document.
14. **Print a count and stop at zero.**
    Why: a script reported "True" for a walk map that was empty, so the game built it again at every start. (*measured*) It came back: a tool ended with "saved True", and above it stood "Login Failed" and "can build False". (*measured* once) A script was to make six films, made one and ended without an error: as a list of defaults `${@:-0 1 3}` is three words in bash and one single word in zsh. (*measured* once)
    Check: the number of built things, with the expected number beside it. A script prints what it is going to run before the first job; `(( $# )) || set -- 0 1 3` gives three words in both shells. Look for the one line that proves the result, and let the script itself say FAILED when it is missing.
15. **Repair the generator or its input, never the file it writes, and compare each new output with the last one, item by item.**
    Why: a generator can move thousands of things. A comparison proved that one lamp changed and nothing else. (*measured*) Somebody corrected a place by hand in a generated data file. The next run of the generator put the old value back without a word, and only the comparison showed it. (*seen* once)
    Check: only the intended items differ. The first line of each generated file names the script that writes it.
16. **Run every user of a shared script after you change it, and read every caller of a shared question before you widen it.**
    Why: a repair for one model broke another model's script. Building all again showed eight of nine identical in every point. (*measured*) A key did nothing in one scene, because the question "are we in a scene?" said no there. Making it say yes was one line and passed its test, but 14 places ask it, and one of them says no on purpose: black bars would have covered the picture. And a list of names in shared code caught a stranger: a rule for everything called "out" also moved the "out" of another scene. (*seen* once each, by reading)
    Check: old and new output of every user; the difference is 0 except where you meant it. Repair it where the key is read, not in the question that all ask. Search all scenes for each name on such a list, also the changes that are not in yet.
17. **Test formulas, shader text and editor scripts outside the engine first.**
    Why: 38 shader texts compiled in a small stand-in. It caught a missing input that would have turned most models grey. (*measured*) Another preview draws the real shader text in seconds beside the target picture. It showed stains like a cow's hide and rain drops like stars before the engine had run once. (*seen* once; the light of the scene is not in it) A script that builds materials inside the editor stopped on the test machine after 71 s, because of one name that did not exist, and the round had to start again. The trial compile covers only compiled code. (*measured* once)
    Check: the preview and the real formula agree; 0 compile errors. A search for unknown names, for Python `python3 -m pyflakes`, takes a second; it sits in the one step through which every file is sent.
18. **Read the odd number in a tool's log.**
    Why: a cutting tool painted the wrong area on 2 of 13 models, unnoticed for a day. Its log had said 22.6 for one and 4 to 9 for the others. (*measured*)
    Check: the script marks values far from the family's middle.
19. **Build the unchanged version first on a new machine.**
    Why: another system changed line ends and rounding, and whole numbers were 32 bit there and overflowed without a word. (*measured*)
    Check: old and new machine give the same output before you change anything.
20. **Count memory for each asset you open in a batch job.**
    Why: nine detailed characters opened in one run used 32 GB; all scenes checked at once took 5.4 GB; a forgotten server held 8. (*measured*) A script that had built one character saved the folder of all. For that it loaded the finished ones again, 27 GB; the system ran out of memory and the build was lost. (*measured* once)
    Check: two or three heavy assets for each start; print free memory before each job. A job saves only what it has made.
21. **Never name a script like a standard module.**
    Why: a library imported the file by accident, ran it, and it overwrote another helper's model. (*seen*)
    Check: look for the name in the standard library before you save.
22. **Ask an image AI for one mood picture of the screen, then for part sheets in that style.**
    Why: front view, flat light, plain background and wide gaps let a script cut the parts out. Sheets with four views were enough for eight models. (*measured*)
    Check: the cutting script finds the expected number of parts.
23. **Stop the round when the compile fails, and prove that the test ran the new code.**
    Why: the compile ran through a remote command that always reported success. After a failed one the old game was tested for 10 minutes, and its result nearly counted for the new code. (*measured* once) The same trap waits inside shell scripts: a failing step piped into `tail` passes unnoticed even with `set -e`, and `test && step || echo none` calls a failed step "none". (*seen* once, before it did harm) Searched for by a script, 107 shell scripts of one game held 7 such places, those of lesson 24 included; one of them was right as it was. (*measured* once)
    Check: decide by the compiler's own result line, use `pipefail` and a plain `if`, and fake a failure once: the round stops. Let every round begin with `python3 scripts/shell.py <all its scripts>`: it is red for these traps, but not for a script that never stops at a failure at all. In the log of the test, look for one line that only the new code can write.
24. **Let a script wait for a file or for a line in a fixed form, never for words in a log that people write.**
    Why: a job waited for the words "round is through" in a shared log. Somebody wrote there what they would write later, with the same words, and the job started too early and took the machine for 30 s, just before a test. (*measured* once)
    Check: `scripts/shell.py` is red for a waiting loop whose pattern has no `^`. And write the announcement into the log once: the script goes on waiting. Best is a file of its own that only the finished job makes.
25. **Let no script take the real project as its default folder, and let it write only when it is told "write".**
    Why: a trial script had a slip, so the name of its copy was empty, and three scripts that bring changes in fell back to the project itself. 13 files were changed while others worked with them. It was noticed at once, everybody stopped for some minutes, and the old state was proven file by file. (*measured* once) Later somebody only wanted to look and ran three such scripts on the real project with `-n`. Two knew it. The third passed it over and wrote four files while a build was beginning. Nothing was lost: it was said at once, nothing was touched twice, and the old state was proven from the copy on another computer. (*seen* once)
    Check: start each such script without a folder and with an empty one: both are refused. The real project has to be written out, for example as `.`; in a shell script `${COPY:?}` stops at an empty name. Looking is the default and ends with an error, so that nobody takes it for done. Every option that a script does not know stops it before the first write. Run each one on a copy with nothing, `-n`, a wrong option and a misspelt word: not one byte changes. With the right word it does. A folder for tries is no proof either: look whether anything else was written.
