# Lessons: a queue of jobs on a second computer

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

The big lock and how to stop a job over there: lesson 7 of [lessons.md](lessons.md). A counter that stops at zero: lesson 14 there.

1. **Stop the whole queue at the first "host is down".**
   Why: after a power cut 13 test films ended within 2 seconds each, with 0 pictures, and each one looked like a finished test. (*measured* once)
   Check: after every remote run two questions: is there a connection error in the log, and is the number of pictures above zero? If not, the round stops and says so.
2. **Let one waiting job hold the lock while the other computer is away.**
   Why: then nobody else's job runs into nothing. A second waiting script beside the first one fails: a job slipped into the gap between the two and broke off without a picture. (*seen* once each)
   Check: waiting, the look at the files (lesson 4) and the job itself are one chain with one lock. The wait has an end, ours 12 hours, and says when it gives up.
3. **Tell the causes apart before you alarm anybody.**
   Why: the other computer was gone in the middle of a test, and the test was the first suspect. This computer had switched to battery in the same minute, so it was a power cut. (*measured* once)
   Check: three quick looks: does the router answer, has your own address changed, and was your own computer on battery at that moment (macOS: `pmset -g log`, lines with "Using Batt")?
4. **After a power cut check who answers, and then look for broken files, before anybody builds on them.**
   Why: the computer can come back under another address, and a file that was being written can be empty or full of zeros and still have the right name. (a precaution: of 632 files of that day none was broken, *measured* once)
   Check: compare the ssh fingerprint with the one you know, and do not switch that check off. Then test every file of the last hours: length above zero, not all zeros, the right first and last bytes.
5. **Give "is the computer free?" three answers: yes, no, and no answer. Only yes means yes.**
   Why: a computer that is off does not say "busy". A script that looks for that word takes the silence for "free" and starts a job that runs into nothing. (a conclusion after the power cut)
   Check: the question stands inside the script that starts the job, not in a script beside it.
6. **Keep a script that is copied only when its turn comes runnable at every moment.**
   Why: a job waits in the queue and takes its files at the start. That is useful, because one turn can then answer three questions instead of one. It also takes whatever half-finished state is there. (*seen* once)
   Check: test the script after every edit, and switch an unfinished part off by a word instead of leaving it open.
7. **When code and sounds are ready, compile before a pause and not after it.**
   Why: errors then show hours earlier, and the pause can be used to repair them. (*seen* once)
   Check: before the computer is given away, ask what is ready to compile.
8. **After the first run of a new script, open the place where its result should lie. Do not trust its own report.**
   Why: a script that keeps test films on the other computer said "kept" after every film, with the number of files. One dollar sign too many, in the part that runs over there, had put all of them into one folder, and each film wiped the one before. Nine films were lost and had to be made again. (*measured* once) The same can happen on your own computer: zsh found a mistake in the middle of a block of commands and ran none of it, not even the lines before the mistake, so notes that seemed to be saved were not. (*seen* once)
   Check: after the first job: is the folder there, under its own name, with that number of files? After the second: is the first one still there? For copies that others build on, let a second program look: lesson 15 of [patches.md](patches.md).
9. **Make the overview sheets on the computer that made the pictures, and fetch only the finished sheet.**
   Why: only one file travels instead of hundreds. It took seconds instead of minutes, and your own computer stays free. (*seen* once)
   Check: a sheet is only for the first look, because small pictures hide faults (lesson 5 of [measure-first](../../measure-first/references/lessons.md)). It shows the number of each picture, the single ones stay over there until the round has been judged, and whatever a verdict depends on is fetched at full size.
10. **Let an agent look at small pictures and at sheets first.**
    Why: in the agent program that we use, every picture that is opened stays whole in the record of the session. That filled a disk with 10 GB. (*measured* once)
    Check: 1000 pixels on the longer side for a look, and one sheet instead of many pictures. Cut out and enlarge the spot that a verdict depends on. Look at the free space before a long round of pictures, not after it.
