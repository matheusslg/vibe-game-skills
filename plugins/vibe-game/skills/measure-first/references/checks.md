# Lessons: checks that can be trusted

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

A check is a script or a robot that says pass or fail about the game. This page is about checks that stay green, or turn red, for the wrong reason, and about handing their findings on. Breaking something on purpose: lesson 4 of [lessons.md](lessons.md). What a check left out: lesson 18 there. Rules switched off one by one: lesson 18 of [robot-playtest](../../robot-playtest/references/lessons.md).

1. **Make the base clean before you plant faults in it, and count only what the base does not have.**
   Why: a check reported 20 of 20 planted faults as seen. The base had one real fault of its own, so every copy was red whatever had been planted, and the 20 meant nothing. (*measured* once)
   Check: run the check on the unchanged version first: 0 findings. Each planted fault then has to add a finding of its own.
2. **Let a planted fault look for a row by its words, never by a typed number.**
   Why: planted faults that searched the data of a film for a number of seconds all died with the next recording of the voices, because it moved every time. (*seen* once)
   Check: the check prints how many faults it could plant. One that finds no place to go is red, not left out.
3. **Let a test read its numbers from the game's own files.**
   Why: a test with a copy of the numbers says nothing about the game after the next change. Another one took the lengths of clips from the source they were once made of, not from the files that the game plays. (*seen* once each)
   Check: change a number in a copy of the game's file only: the test has to notice it. When the test takes the folder of the game as an argument, the same test runs on a copy with the change in it, and nothing has to be altered in it when the change goes in. Then everything it reads comes from the copy, the lists and papers too, not only the code. (*seen* once) Use the game's own loader too, and never count the bytes yourself: a script began four bytes too late in the header of a model file, the axes were mixed up, and the first numbers still looked plausible. (*seen* once)
4. **Before you believe "no difference", move something that must make a difference, and see that the test notices.**
   Why: "the same with and without the lamp" was an empty result. The lamp had been taken away inside one program, but the test starts further programs, and they read the file again with the lamp in it. It came out only because the result also stayed the same with the lamp in a clearly wrong place. (*seen* once) Another check found "nothing new" about a door. A module that it borrowed had put functions of its own in place of the real ones, and those knew no doors. (*seen* once) It came back: old and new code gave the same numbers to the last digit, because the test never reached the changed lines. (*seen* once)
   Check: one run with the thing in an absurd place. Ask too whether any of the simulated players comes past the changed place: here none did, so one was added.
5. **Test a large surface with points all over it, not at its corners.**
   Why: a check for "is there something solid where one sees something?" looked at corners only and wrote "all good". With points all over, two real faults came up at once: window sills that ran as bars of 5 m through the rooms next door, and masonry that one could walk through. (*measured* once) A picture had not shown the bar, because from there it lay almost exactly on the lower edge of the window.
   Check: when a test is silent about something you know, look at the test first. That is how this gap was found: somebody had written "only seen, not solid".
6. **Write limits as shares, not as counts.**
   Why: "at most 5 of 12" broke when the 12 plays became 39. (*seen* once)
   Check: the limit is a percentage, and the number of cases stands beside the result.
7. **Let a drawing or a search hit a real picture of today, with its fault, before it may judge the cure.**
   Why: in a calculated picture with guessed sizes the things lay 52 to 59 points beside their real places. With sizes measured in a picture of the game they lay 5 beside them. (*measured* once) The same way worked twice more. A drawing first had to show the known fault of a film (trousers filled 24% of the picture), and only then was it used to choose new cameras. And the rules by which a game draws an effect on a surface were rebuilt in 50 lines: first the state of today, held against a picture of the game, then the proposal. (*measured* once, *seen* once) It came back: a camera for measuring stood 90 degrees wrong and called everything free. The rejected version would have shown it, had anybody sent it through first. (*measured* once)
   Check: draw today's faulty picture from your numbers first. Only when the fault shows in it as well do you believe what the search says about a better place.
8. **Run a new test on every state on the way: before the cure, after its first part, after all of it.**
   Why: three states of one cure were run, and the one in the middle showed that the first part alone was not enough. (*seen* once) It came back in another form: a new test failed the version that a reviewer had sent back, so it seemed right. The line for the reviewer's second complaint said "good". (*seen* once)
   Check: a test that is green before the cure does not test the cure. Every complaint has a line of its own, and that line is red for the rejected version.
9. **Go through all the exits of an action, not only its normal end.**
   Why: a work of the hands was tested when it was done, broken off, begun again at once, called away, interrupted by a fall, and followed by the next one straight after. The normal way showed the smallest fault. (*seen* once)
   Check: make the list of exits from the code, with one test for each. A neighbour's fault that turns up on the way is reported, not slipped into a change that was allowed for one thing only.
10. **List the states that no run ever reaches.**
    Why: a robot that plays well is never caught at a lock. What happens then came up only when a switch for the test made it happen. (*seen* once)
    Check: for each state in the code: which run enters it? The others get a switch, and the game itself writes that the state has begun (lesson 23 of [robot-playtest](../../robot-playtest/references/lessons.md)).
11. **Prove "only the look has changed" by running the old and the new code side by side.**
    Why: the functions were cut out of the source, old and new, put into empty shells and given the same input. All numbers that the rules use were equal in every picture, which is worth more than a careful reading. (*measured* once)
    Check: name the numbers that may differ before the run. All others are equal to the last digit. When a new check is wrong by exactly half a turn, or finds exactly nothing, look first at the shells, the stand-ins for the rest of the game: one of ours answered "no turn" to every question and looked like a fault of the code. (*seen* once)
12. **Lay a new film beside the same picture numbers of the round before.**
    Why: a reviewer called a film good, because each picture looked fine alone. In a close-up of two hands one hand had slid out of the picture, and only the comparison showed it. (*seen* once)
    Check: two rows with the same numbers, and for each pair the question: what is gone, what is new? After a new recording of the voices the numbers have shifted: then pair the pictures by the word that is being spoken. "Better" needs the same proof as "worse": a wait was praised as shorter because its pictures had more life. By the log it was 85 s instead of 88, which nobody feels. (*measured* once) And let a second reader look at all the pictures, not at a choice of them: ours found eight things that the author of the scene had not seen. (*seen* once)
13. **Check a list of what to look at against the list of changes, not only against the scenes.**
    Why: a good list of 20 points for a test film still lacked one whole change and the end of several others. (*seen* once)
    Check: three questions for each change: its main moment, the first picture after it (is something left behind, there twice, does it jump?), and the second thing of a pair, because a list usually names only the first of two tools or two hands.
14. **Read the answer of a check before you write "done".**
    Why: the check and the message "done" stood in one command. So a change was reported that would not have compiled. (*seen* once)
    Check: the check is a command of its own. A "maybe" from a checker is looked up by hand and not waved through. Read the answer once without a filter: a filter against noise also threw away the one line that mattered, because the name of a piece contained a word that the filter removes. (*seen* once)
15. **Hand over a fault with the numbers of its pictures, and mark your own guess as a guess.**
    Why: a fault was handed on with its picture numbers and a guess at the cause. The guess was wrong, and the helper measured instead of believing it. (*seen* once) A picture number was given with the wrong film. There the picture with this number was fine, so the fault seemed not to exist. (*seen* once)
    Check: three lines: what one sees, in which film and in which pictures, and "I suspect".
16. **Before you call somebody's number wrong, say where each of the two numbers was measured: in the script, in the exported file or in the game.**
    Why: a point measured in the game was held against the numbers in the script that builds the model, and called wrong by 14 cm. The export moves the zero of that model by exactly this much, so the point had been right. (*measured* once)
    Check: follow the model through every step up to the game and look for a step that moves its zero. Each number in a message says to which of the three it belongs.
17. **Give a correction the same proof as a statement.**
    Why: somebody took back a true number, because they had read only half of the script that made it, and then had to take back the correction. (*seen* once)
    Check: before you write "I was wrong", read the whole script that makes the number. Once the mistake is proven, send the correction at once: others may already be changing their work.
18. **Give each picture one of three answers: good, bad, or cannot tell.**
    Why: a picture that was too dark to read had been passed as good. It held a real fault, which came out an hour later. (*seen* once) "The hero turns without a step" was written about a film in which the feet were below the frame. The stand showed that each foot is lifted one to three times. (*simulated* once)
    Check: brighten and enlarge it first. What still cannot be read is reported as "cannot tell", with a request for a better picture of the same moment. The other way round, enlarge before you call something a fault: from afar somebody seemed to lower the telephone while speaking. It was at the ear on the far side. (*seen* once) A quick verdict names the places that were looked at. "The flipping is gone" was said of the whole and was wrong for one place. (*seen* once) What is not in the picture is "not seen", and it is measured elsewhere.
19. **Give every key number that a test robot prints a lower limit, and lay it beside the number of the last release.**
    Why: a robot used one tool for the same time in every build. The tool did 22 points of its work, then 5, then 4, and in the fourth build nothing. Every run said "passed", because the number stood in the log and nobody compared it. (*measured* over four builds) The tool was in order, the robot aimed it wrongly: lesson 2 of [what-robots-miss.md](../../robot-playtest/references/what-robots-miss.md).
    Check: the run fails when a tool achieves less than a fixed share. With each release goes a short table: key number, last release, this release. Try the limit on the old builds: the fall from 22 to 5 has to be red already.
20. **Let the limit of a test ask for what the eye wants, not for a number that stands in for it.**
    Why: a test asked how many degrees a face lies beside the middle of the picture, and passed a face that was cut off: lesson 13 of [play-camera.md](../../tune-game-feel/references/play-camera.md). The eye wants the whole head in the frame. (*seen* once, in the game) The distance from an ear to a telephone was measured along one side of the telephone only. Lying aslant, it passed with a corner at the ear. (*measured* once)
    Check: say the limit aloud as a wish for the picture. When it sounds like "degrees" or "centimetres", look for a case that keeps the number and still looks wrong. Measure in all directions, and from the part that does the work, here the earpiece and not the edge. Then set the limit between the good version and the rejected one: 0.0 and 3.5 cm gave a limit of 2.
21. **Print which cases are new and which are gone, not only how many there are.**
    Why: a total can stay the same while one case goes and another one comes. (a precaution, from a check of who can see whom)
    Check: two lists beside the total: new, gone. The same total alone proves nothing. What a line of a pass has to name: lesson 16 of [robot-playtest](../../robot-playtest/references/lessons.md).
22. **Say "there is no way" only after a search, never after examples.**
    Why: somebody tried five things that a player might do in a trap. All five failed, and "nothing helps any more" was nearly reported. A search over the whole place found a safe strip at its edge. (*simulated* once)
    Check: a grid over the whole place and over all moments, with the number of tries beside the answer. Five examples can show that there is a way, never that there is none.
23. **Ask for a limit only in the phase for which it was made.**
    Why: an arm that is nearly straight is a fault while the hand reaches for something, and normal while the arm hangs. A test counted both. (*seen* once)
    Check: tie the phase to events, such as from the start of the reach to the touch, not to seconds. Then plant a straight arm twice: in the reach it is red, in the hanging phase it is green.
24. **Work out how often a fault can appear before you cure it.**
    Why: in one picture somebody stood half behind a post. The camera was free at that moment, so the same scene was calculated from many random places. On average the post hides the person for 7% of a moment that lasts 1.4 s. It was left alone. (*simulated* once)
    Check: share of the cases times length of the moment, beside the price of the cure. This is for free cameras; a placed shot has to be right every time.
25. **Read where the largest value lies, even when the count says 0.**
    Why: "0 jumps, largest step 55 cm" stood at the end of every log, with its place. The place was always 40 to 54 cm in front of a shut door. The fault had been written there for several builds: lesson 16 of [play-camera.md](../../tune-game-feel/references/play-camera.md). (*measured*, in old logs)
    Check: print the three largest values with their places, not only how many are over the limit. When the same kind of place comes back, go and look.
