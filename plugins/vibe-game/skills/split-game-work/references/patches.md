# Lessons: many changes, one project

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

How one change is delivered: lesson 5 of [lessons.md](lessons.md). Scripts that write only when they are told to: lesson 25 there. Generators: lesson 15.

1. **Rehearse the whole row of changes on a clone, in the order in which they will go in.**
   Why: thirteen changes from four helpers went into the project one after the other without a surprise. (*measured* once)
   Check: on the clone each change is looked at, written, and has to refuse a second time. Then the same script runs again with one more word, on the project, and stops at the first error. It ends with checks over the whole: names, old clips, and each changed file with its lines added and lost. A clone takes no space where the file system shares its blocks (`cp -c` on a Mac). Rounds that touch the same file are tried each alone and all together. A change that still waits for a yes gets a way back, and that is tried too: afterwards every file is the original, byte for byte.
2. **Count the lines of every shared file before and after: some more, none lost.**
   Why: a script opened a list for writing and read it in the same expression. Opening empties the file at once, so a list of 98 names would have shrunk to its own 6. The first rehearsal said "good", because it had counted only the new files. (*measured* once, on a copy)
   Check: read everything first, then open for writing. The rehearsal compares each file that was touched with its original and says "6 more, 0 lost". The script itself refuses to write when anything is lost.
3. **Load and run the finished file once. Lines that fit prove nothing.**
   Why: a text that was put into a large shared script used eight names that stood there already. The later one wins without a word, for everything above it too: 13 old clips and all six new ones would have come out wrong or broken. Every comparison of lines had been green. (*measured* once, on a copy)
   Check: no name is made twice. Every old product is made with the old file and with the new one, and both are equal (ours: 227 clips in 20 s). A check that stops because a helper file is missing on the clone has proven nothing: complete the clone and run it again.
4. **Stamp a cache with a version number that you raise on purpose, not with the source of its tool.**
   Why: a list held, for each recorded voice, the places where the lips close, stamped with the sound and with the whole source of the tool that listens. A harmless change of the tool made every entry count as old, and the next tool would have gone on without them, without a word. (*seen* once)
   Check: the number rises only when the result changes. Whoever reads the cache stops when most entries are out of date.
5. **Make the real result the default of a generator, and the exception a switch.**
   Why: a generator left out what nobody can see only when a variable had been set. Run without it, it brought back 300 parked cars and 2,300 other things. Only the comparison with the last good output showed it, before anything was taken over. (*measured* once)
   Check: started without any switch, the generator makes what the last build has.
6. **Before you clear away old work, ask which scripts still name it.**
   Why: 3 GB of old takes and models could go. Fifteen other folders had to stay, because scripts still read them. (*seen* once)
   Check: list by name and size, and search all scripts for each name. What was made for the owner is compared byte for byte with its second copy. Then the owner says yes, and only what nobody names is deleted.
7. **Take a number from the one who makes the thing, together with its delay and its side.**
   Why: somebody worked out the places of things in a hand a second time, and that was right for the old clips only. Somebody else calculated the rounds of a guard without the delay that the code has. And a thing ordered "on the right" would have lain on the left, because the side had not been worked out from where the person faces. (*seen* once each)
   Check: whoever makes a clip writes a file with the place of each thing, 30 times a second, and everybody reads that file. A side is worked out once from where the person faces and is passed on as a coordinate. Whatever follows softly comes with its delay in seconds or degrees.
8. **Keep the old checks running, and change one only when the scene itself was changed on purpose.**
   Why: after an accepted drawing had changed the order of two movements an old check was red. There the check was out of date, not the scene. Another one stopped with "does not compile", because its stand-in for the engine did not know a new call. (*seen* once each) A check that plays the game's code against a stand-in had not compiled since somebody else's round, and nobody noticed until it was run again. (*seen* once)
   Check: run the checks of your neighbours too. The changed check holds for the new build, and the old build keeps the old one. Write an exception by place ("the camera looks at a page from less than 45 cm"), never by seconds: they move with the next build, and the check cries wolf. A check that compares old with new dies on the day on which the change goes in. Let it make the old state by undoing the change on a copy, then it stays, and it says so when somebody has touched those lines. Where nothing may change, ask for "the same to the last digit". After you repair a check, run something that was good before: one repair cured its case and cried wolf at another. (*seen* once) When a check fails, move the thing and do not loosen the number. After every round run the checks of all the files that it touches.
9. **Freeze a copy of the accepted state before a big trial begins.**
   Why: the outside of a house was being rebuilt in the workshop when three small things from the same house were needed in the game. They went out from a frozen copy, and nothing of the trial came along. (*seen* once) The other way round it goes wrong too: a better version of a file was put in place 35 seconds after the step that takes it had run. (*measured* once, found by comparing the bytes)
   Check: the script that delivers takes the frozen folder by itself and prints its name. When the trial has its yes, set it back. Before you save over a file, ask who is reading it right now, and compare the two versions. A new version went into the folder from which somebody was building, and somebody else copied a fresh file over changes of their own that were not in git. (*seen* once each) A test that reads a file somebody else is writing gets a copy of its own, or it fails for a reason that is not there. (*seen* once) After you have handed files over, change them only with a message that names the minute.
10. **Search for a name before you give it, and search big scripts for names that are there twice.**
    Why: it happened five times in one day. A switch for a test robot existed already. A check for "is it already in?" found somebody else's older thing of the same name. Constants stood twice in long scripts, where the later one silently wins. `from module import *` overwrote a flag of the test itself. (*seen* once each) Three local names in C++ hid names of the class, which only the compiler for Windows refused. A small text check had said so once, and it had been taken for a false alarm. (*seen* once each)
    Check: the finished files can still be right while the next build is wrong, so compare what the source would make today with what is there. "Is it in?" asks for the exact new name.
11. **After every cure search for the siblings of the fault.**
    Why: a camera behind one hiding place had been moved back long ago. The place beside it used the same height without the distance. (*seen* once) When a place moved, six other things still counted from the old mark: the restart, a prompt, a flash, a goal sign, cameras and a clock.
    Check: search the code for the same line, and for the old name, and go through every hit. When you copy a check, look for each name in it that belongs to the old case: one compared a new person with the ear of the old one.
12. **Hang a new section of a shared text on a heading, never on the last row of the section before it.**
    Why: two changes by the same helper met on one row. (*seen* once)
    Check: when a place is rebuilt in parts, write the one command for all parts before the first part comes. Run it on today's state, which is the control, and then break the place on purpose, once for each rule.
13. **Call a build ready only after three things: the whole mission in one go, a copy that is compared file by file, and two short pieces played from the copy.**
    Why: each one finds something else. The comparison once found seven files that the new build no longer has and that were still lying in the player's folder. (*measured* once) Our last five builds went out in this way.
    Check: the whole mission runs with the final code and with no failed and no skipped step. The comparison ends with "different: 0". The two pieces, ours the beginning and one from the middle, are started like the player starts the game. Only then tell the person that they can play.
14. **After a cure follow the whole way to its end once more, because a cure can uncover the next fault.**
    Why: as long as a wrong picture stood on the screen, nobody could see that the right one would be taken from inside a shut door. One line repaired the first fault and showed the second. (*seen* once)
    Check: somebody who knows the system reads even a cure of one line, and a new test provokes the case.
15. **Call a copy complete only when a second program has asked each thing in it what it needs.**
    Why: a copy reported itself as checked and in place, and 31 of 40 files were missing. It had compared with its own list. A second program, which opens the target, found it. (*measured* once)
    Check: keep the two apart. The second one leaves out invisible helper boxes, or it cries at every run and nobody reads it any more. Before a second try put the last good state somewhere else: a copy that keeps "the one before" now keeps the broken one.
16. **Before you replace a piece under its old name, search the whole map for that name.**
    Why: the same stand-in lay in three other rooms. There the new piece, made for one room, would have turned up as well. (*seen* once, before the build)
    Check: print every place where the name is used. If only one of them is meant, the new piece gets a new name; here that cost one word in the code.
