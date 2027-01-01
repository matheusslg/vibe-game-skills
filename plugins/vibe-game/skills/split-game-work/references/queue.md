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
   Check: test the script after every edit, and switch an unfinished part off by a word instead of leaving it open. Move a new version into its place only behind a check that has passed: `chmod +x new.sh && zsh -n new.sh && mv new.sh job.sh`. It finds mistakes in the syntax only, and without the right to run, the job never starts. (tried)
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
11. **Let a script that waits for a program end by itself, also when that program never started.**
    Why: a script on another computer waited in "as long as it has not ended". The program had never started, and nobody was told. The time limit ended the program and not the loop. So a shared computer stood still for 30 minutes. (*measured* once)
    Check: after the start ask whether there is a process at all. The time limit ends the loop. Try it with a name that does not exist. The same for a loop that tries again until something is right: whoever tests such a script gives the test a time limit of its own, or a failure looks like waiting.
12. **Give the lock an end of its own, on the side that holds it, and let a watcher report any lock that is held longer than the longest normal job.**
    Why: the script of lesson 11 kept the lock all that time. The watcher said nothing, and its silence was taken for work. (*seen* once)
    Check: on a Mac for example `lockf -k lock perl -e 'alarm shift; exec @ARGV or die "not started"' 600 ./job.sh`. Without `or die` a script that is not found counts as a success. The alarm ends only the script: what it had started ran on while the lock was free again. So `job.sh` gives the real work a group of its own and ends the whole group: `perl -e 'setpgrp; exec @ARGV or die "not started"' ./work.sh & job=$!`, then `trap 'kill -- -$job; sleep 5; kill -9 -- -$job; exit 1' ALRM INT TERM HUP`, then `wait $job`. The other three signals are for somebody who ends the script by hand, and the `-9` is for work that does not listen. Something that opens a group of its own still gets away. (`set -m` would do the same, but in zsh it stops the script when there is no terminal.) What runs on another computer is ended over there first, by the process number that it wrote into a file at its start. (*measured* once each: here with dummies, over there with a job that hung on purpose) Before you tell somebody "my job is waiting in the queue", look who holds the lock: it was the job itself. (*seen* once)
13. **Read a script that another script has written before it runs for the first time, and let its first run only print.**
    Why: the program of lesson 11 had not started because of one wrong path: zsh's `echo` had turned the `\t` in it into a tab, as in lesson 14 of [lessons.md](lessons.md). (*measured* once) Nobody had looked at the finished script.
    Check: write such scripts with `print -r --` or a heredoc with a quoted word, and look at them once with `cat -vet`. The first job of a new runner writes one line and ends. For Windows: in `if not exist X mkdir X & copy a b` the copy belongs to the `if` too and is skipped when X exists; `(if not exist X mkdir X) & copy a b` is right. (*seen* once)
14. **Go on to the next job only when the last one has printed its own word of success.**
    Why: one job stopped with "disk too full". The queue went on, did the rest and reported all of them as done. (*seen* once) Looking for known bad words finds only the ones that you know. It came back in a build script: the step that copies the sources printed "pushed" also when the copying had failed. The old code would have been compiled, with "Succeeded" at the end. (*seen* once, before it did harm)
    Check: each job ends with a fixed word that it writes only at its very end, as in lesson 14 of [lessons.md](lessons.md). No word: the queue stops and names the job. An empty log is not yet a failure: the job may still be waiting in the line. Look whether it has begun before you judge it.
15. **Ask for free disk space right before the run, with room to spare.**
    Why: half a gigabyte above the limit was gone within minutes, because others write as well. One waiting job was stopped twice by this. (*measured* once) A look at the disk and the job were sent off in the same step. The look said no, and the job was running already. (*seen* once) Free space also comes and goes by itself. On one computer it fell from 10.1 to 8.0 GB in nine minutes, because the system had made two more swap files. On another it was 7.7 GB while a film was being recorded and 17.7 a minute later, when the raw pictures were gone. (*measured* once each)
    Check: clear at least 1 GB more than the limit asks for, and let the job ask again when its turn comes. Give the job a limit at which it stops by itself, and let it look again before each step. The plan for one run counted on 18 GB of free space. There were 16.4, the limit was 17, so the job stopped, and the disk did not fill up. (*measured* once) The look belongs into the script that starts the job, and no answer counts as no, as in lesson 5. Before you delete anything, ask what the running job will give back, and measure again when it is done.
16. **On a computer that many share, stand in the line. Do not wait for a quiet minute.**
    Why: a measurement waited for two hours for a moment in which nothing else ran. That moment never came. (*measured* once)
    Check: take a turn like everybody else, and hold the lock for the time of the measurement.
17. **Give a quick look a line of its own, not the name of the heavy job.**
    Why: jobs of the same name waited for each other, so a look of some seconds hung behind a bake for its whole length. (*seen* once)
    Check: one name for each kind of work. Two that may not run together share a lock, not a name.
18. **Before you clear a folder on the shared computer, write a list with checksums of what goes.**
    Why: a folder called "jobs" was cleared because "everything is sent again by itself". That was true for one tool and wrong for four others, which read the folder directly (who still names it: lesson 6 of [patches.md](patches.md)). With the list 467 files were back within minutes. (*measured* once)
    Check: take only what is identical to a copy elsewhere, compare again right before you delete, and write out the paths. Then correct the sender's list of what the other computer has, or it will not send them again. Note that the copy that is left is now the only one. When the disk is full, all clear their own intermediate files and ask before they touch anybody else's: that gave 2.5 GB back. (*measured* once) Ask what the files can still answer before they go. Two tables that were about to be deleted held the before and after of a cost that had been reported as not measured. (*seen* once) "May this folder go?" is three questions: which script reads it, is every file the same elsewhere, and who made it? Of five folders two could go, two had to stay, and of one only a part could go. (*seen* once)
19. **Run a small tool on the other computer in a mirror of the project, and bring back only what it wrote.**
    Why: so the computer that somebody works on stays free. (in use since one night)
    Check: nothing comes back when the tool failed, or when one of these files was changed here meanwhile. The tool prints each file that it brings back: that is how lesson 20 was noticed.
20. **Copy every folder that a trial writes to or that the change touches. Link only the rest.**
    Why: a trial copy had a link to a real folder. A round that writes sounds wrote through it, and 28 files came into the project. (*measured* once)
    Check: after every trial look in the project for files that are newer than its start. A trial that reads through a link proves nothing either: lesson 4 of [measure-first](../../measure-first/references/lessons.md). A full copy is not always needed: a check of cameras read the folder of the game and copied only the texts and the new clips, 18 MB instead of 0.7 GB. (*measured* once) A trial folder that is copied back brings its trial values along. Put the real ones back at the end of the script and compare afterwards. (*seen* once)
21. **Move the old result out of the way before a job makes the new one.**
    Why: a drawing step failed, and the picture of the last run still lay there under the same name. It looks like a result. (*seen* once)
    Check: a file that is missing cannot be mistaken for a new one, and the last good one is still there under another name when the job fails. When you may not move it, compare its time with the start of the job. The number of the build in the picture: lesson 6 of [measure-first](../../measure-first/references/lessons.md).
22. **Let every small job take a turn of its own at the shared lock.**
    Why: a row of small jobs held the lock for 20 minutes, and somebody's urgent compile waited behind it. Now each one stands in the line for itself and gets 190 s at most, so others come in between. (*seen* once)
    Check: what only makes sense together keeps one turn, such as a build and its check: lesson 7 of [lessons.md](lessons.md). A round of films takes a turn for each film, so a job that waits only for the lock slips in between two of them. Whoever needs the round to be over waits for its last word, not for the lock. (*seen* once)
23. **Look at the test picture before you queue the step that follows from it.**
    Why: the copy into the game stood in the queue behind the picture that was to allow it. When something odd was found in the picture, the copy was through. (*seen* once; it did no harm)
    Check: a step that cannot be taken back is queued by whoever has seen the picture, and after that.
24. **Close the input of every program in a script that travels through a pipe.**
    Why: a script that is sent as `ssh host bash < job.sh` lies in the input of everything it starts. `ffmpeg` listens for keys there and ate the beginning of the next line: it arrived as `cho` instead of `echo`. When that line began with a `q`, `ffmpeg` took it for "quit" and ended at once instead of after 4 s. A program that reads to the end of its input, such as `cat`, took all the rest. (*seen* once in our work, then tried with dummies)
    Check: `ffmpeg -nostdin`, and `< /dev/null` behind every other program that may read. Or copy the script over and start it there. Do not trust a word of success at the end here: in both trials with `ffmpeg` it was printed all the same.
25. **Rehearse the preparation of a long job alone, before it stands in the line.**
    Why: one folder was missing in the trial copy. The job would have waited for its turn at the machine and then stopped in its first seconds. A rehearsal of everything before the first heavy step found it. (*seen* once)
    Check: a switch such as `PREPARE=1` ends the script right before the heavy step. Every folder, every file and every tool that comes later is asked for there.
