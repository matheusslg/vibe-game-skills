# Lessons: changes that wait, changes that come out again, recordings that many read

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

Between "finished" and "delivered" a change may have to wait, or come out again, and several helpers read the same recording. All of it comes from one game. Many changes that go in together: [patches.md](patches.md). The shared computer: [queue.md](queue.md).

1. **Keep a change for a later release out of the shared files, and work on it in a copy.**
   Why: the plan of a place was to change for the release after the next one. The tests of other helpers read those files every day, and they would have judged something that is not there yet. So the tools were copied into a folder of their own and changed and tested there. The shared files stayed as they were. (*seen* once)
   Check: the folder holds three things: the old files, the new ones, and one command that goes there and back. Try the command both ways on a copy. Right before the change goes in, compare the old files with the project once more: lesson 2.
2. **Let the script that puts a change in know three states of a file: old, new, and changed by somebody else.**
   Why: two states are not enough in a project that many work on. What is neither old nor new has been touched by somebody, and writing would delete their work. (a precaution) In the rehearsal of another script a second run would have put its lines in twice, because it only looked for the line above them. (*seen* once)
   Check: look at all files first, and write only when every one of them is old. Ask for the new text first, because it may contain the old one. Run the script twice: the second run says "in already" and writes nothing. A patch goes in as a whole or not at all: lesson 5 of [lessons.md](lessons.md).
3. **To move one thing in a finished level, move only that thing, and then compare everything.**
   Why: building the level anew would have changed more than was asked for. With one thing moved, exactly one of the 998 boxes of its solid form was different. (*measured* once, on the files)
   Check: print a list of all things with their places before and after: only what you meant may differ. Run every old test on the state of today and on the new one, and compare the answers word for word. Then a fault that is known for long does not hide a new one.
4. **When one part waits for somebody, take it out with a script that can put it back, and release the rest.**
   Why: one part still waited for somebody's work, and everything else was ready. A script took that part out at every place, so the rest could go through its last test. (*seen* once)
   Check: the script counts every place and writes nothing when one of them does not fit. Run it out, in and out again on a copy. Write down what the part still waits for, and the command that brings it back.
5. **When you take a part out, take out what only this part explains, and keep what is right without it.**
   Why: undoing everything that had come in with the part would have brought an older text back, and that text was wrong by now. (found while planning, *seen* once)
   Check: ask two questions of every change that came with it: does the player understand it without the part, and is it right without the part? Then read all texts around the gap from beginning to end once.
6. **Give everybody who makes sheets from the same recording a name of their own for the result.**
   Why: two helpers made picture sheets of one recording at the same time and under the same name. Both got a mixture. (*seen* once)
   Check: the name of the reader is part of the folder. A link to the recording is enough, nothing has to be copied. Remove that link with a command that cannot delete what it points to: on Windows `rmdir` in cmd, without `/s` and not in PowerShell, where the same word is another command. Elsewhere `rm` without `-r` and without a slash at the end.
7. **Write a list of what is to be deleted by hand, and read the difference before it runs.**
   Why: a list was made from an older one with search and replace, and the wrong line had been replaced. Somebody read the difference before it ran, so nothing was lost. (*seen* once)
   Check: lay the new list beside the old one, with the number of lines and the size of what goes. What may stand on such a list at all: lesson 18 of [queue.md](queue.md).
8. **Let the last line of a run say where its full log lies.**
   Why: looking for the log of a whole run, we read an empty folder first and a shortened copy after it. (*seen* once)
   Check: the line has the full path and the number of lines. Whoever reads a log compares that number before they write "nothing in it".
9. **Let a script that sorts rows by known words name every word that it does not know.**
   Why: a new kind of row was not on the list of such a script, and it was missing in the finished file without a word. Only the comparison with the file before showed it. (*seen* once)
   Check: count the rows that go in and the rows that come out, and stop when they differ. The checker has to learn the new kind as well: lesson 17 of [patches.md](patches.md).
10. **Do not let two names differ only by a capital letter.**
    Why: PowerShell takes `$F` and `$f` for the same thing. A loop `foreach($f in $F)` overwrote its own list. (*seen* once)
    Check: search the script for names that are the same in small letters. After the loop the list still has as many entries as before it.
11. **Run the checks of a scene after every round that touches it, the planted faults too.**
    Why: a check that nobody had run for some builds was out of date in two ways: its rules no longer fitted the scene, and its planted faults no longer fitted either. (*seen* once)
    Check: two runs: the scene as it is passes, and each planted fault is caught. What makes old checks break: lesson 8 of [patches.md](patches.md).
