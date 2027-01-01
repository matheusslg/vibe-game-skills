# Changelog

What changed, why, and what it is based on.

## 2026-12-26

**Added:** pages with lessons for eight skills (`references/lessons.md`) and one page for sound (`build-game-assets/references/sound.md`): 128 lessons, at most 25 on a page, each with its reason and a check.

**Why:** the skills say what to do; these pages show what happened to those who did not, with the number.

**Based on:** our own work with AI agents. Treat every number as coming from a single game: a starting point, not a law. Each lesson says whether it was measured, simulated, only seen, or taken from a source.

**Not proven:** no lesson has been tested on an agent yet, with it against without it. Each page says so at the top.

**Added:** pages for twelve kinds of game and one for all games (`start-a-game/references/kinds/`), with 154 numbers that have a source: 129 from developers, papers or guidelines, 25 from press, reports or fan wikis. *Why:* a first number from a finished game is better than a random one. Where nobody published a number, the page says so.

**Made clearer:** the "40 seconds between sights" row for open worlds now says that it is reported: a developer said it in a video interview, which we have not seen ourselves. The source is still one article, label `P`.

**Changed:** `lessons.py add` compares a new rule only with other rules. *Why:* it called 6 of 133 lessons "known already" that were not; now 0. It still found 65 of 69 lightly reworded repeats (68 before); a freely worded one is missed more often, so use `find` first.

**Added:** `lessons.py tested` marks a lesson only if an agent did better with it than without it. All others show as "untested".

**Fixed:** `listen.py` took messages of helpers for words of the person (5 of 5 in one round). It now leaves them out.

**Changed:** `sheet.py` stops if files with different names show the same picture. *Why:* seven test pictures with seven names had shown only two poses. It compares the picture, not the file, because render programs write the time into the file: among 400 renders a comparison of files would have missed 17 of 22 groups. One different pixel already counts as a different picture.

**Changed:** `measure-first`, "too dark": with people in the picture, faces, hands and their edge against the background are measured by themselves. *Why:* a picture had an average brightness of 8%, and a light from the front was planned; the faces were already at 23 to 48%.

**Changed:** `match-the-look`, "nearly black area too high": measure the faces before adding fill light. *Why:* the same case. By calculation the front light would have pushed the faces to 60% and more. Light from behind instead has not been seen in a running game yet.

**Changed:** `build-game-assets` names plants among the things to look for as a professional asset first. *Why:* a person rejected bushes built by script from one scan, and flat lawns, by eye.

**Added:** a row "Known by heart" with the source of each in the plan template. *Why:* the rule "look for a professional asset first" was known, and the mistake still came back.

**Added:** a section "State of the builds" in the plan template, and a sentence about it in rule 6 of `split-game-work`: one file, one keeper, what is in which build and what is frozen until when. *Why:* messages between helpers crossed three times within 12 minutes, and two files were reported as missing that were already there. With the file in use, messages crossed two more times in 1 h 45, and one helper started a job 2 to 3 minutes after the order to stop; so it is also read right before every heavy job. That this is enough is not shown yet.

**Changed:** `split-game-work`, rule 4: the script that starts heavy jobs reads the state file itself. *Why:* the rule to read it was missed twice within an hour. One helper's scripts refuse now, and that was tested; whether it holds for all is not shown yet.

**Added:** a row in the table of runs in `robot-playtest`: every use that opens a fixed view, from where a person would stand. *Why:* at a keypad the player's own back filled the picture. An earlier test had passed because the robot stood elsewhere.

**Changed:** `measure-first`, lesson 10: after an import or a rebuild of materials the scene is played in two starts. *Why:* an object stayed completely black for more than 6 seconds of a film and was right in the second start of the same build. Two pictures some seconds apart would both have shown the fault.

**Added:** a first line under "What the robot cannot see" in `robot-playtest`: whether a thing can be seen at all. *Why:* clues that a mission depends on had never been visible in the game, and the robot passed that mission every time, because it finds them by position.

**Changed:** `playlog.py` also fails on "Default Material will be used". *Why:* six posters hung in a city as grey default material, and the log had said so. The tool would have caught that line only because it also contains the word "missing"; the same warning without that word passed as green in a small test log.

**Added:** `playlog.py --expect TEXT`, as often as you like: red if a text is not in the log. *Why:* a run was started with the switch for the other ending and played the usual one, with exit code 0 and seven good pictures; from that starting point the switch did nothing. An empty text is red too, because an empty variable in a script would otherwise check nothing.

**Fixed:** six of the ten small scripts passed over a switch they did not know: `playlog.py`, `starts.py`, `listen.py`, `lessons.py`, `ab.py` and `targets.py history`. They refuse it now. *Why:* on a log of build 12, `playlog.py --version=13` was green, because only `--version 13` was understood. The other four already stopped with an error.

**Added:** a sentence about `--expect` in `robot-playtest`. *Why:* a switch that nobody reads about is not used.

**Added:** a line in `robot-playtest`, "What the robot cannot see": whether a thing is drawn where it really is. *Why:* dirt on a floor was drawn a quarter turn away from the cells the tool cleans. In a simulation only 43% of the real dirt lay under dirt that could be seen. No run of the robot noticed it, because it aims by the cells.

**Added:** a row in the table of runs in `robot-playtest`: every cutscene and every action of the hands as a recording. *Why:* one evening with recordings showed four faults that nobody had noticed in pictures taken every 6 seconds, among them a body that came down from the ceiling and a tool held the wrong way round.

**Added:** `match-the-look/references/words.md`: 21 rows from what one sees ("the car floats") to the word, the request, the check and the cost; four of them for 2D. `match-the-look` step 5 points there. *Why:* the skill said in which order to repair a picture, but not what the missing thing is called.

**Added:** in step 5: placeholder models first, every effect as a switch in the running game, and "too strong is a fault as well". *Why:* in three demonstration videos about such words, models or landscapes changed as well under the name of an effect, and one light effect looked like two clouds.

**Tested:** the same request ("my snow level looks like white paper") to fresh agents, 12 points fixed beforehand. Two runs without the text: 4.5 and 5. Two with it: 11.5 and 12. Without it nobody replaced the models first, asked for a switch for every effect or for its cost switched on and off. The text also did harm: one of the two took a frozen lake for open water, because the row said so. Repaired; one more run: 12, lake frozen. A 2D request, one run each: 7.5 and 8 of 8, so the 2D rows have not been shown to help.

**Not proven:** only the written work orders were judged, no picture and no game. The points were written and given by the author of the text, and six of them ask for the word itself; the other six alone give 2 and 2 without the text, 5.5 and 6 with it. Five runs with snow and two with 2D are few. Sizes and costs in the table are first guesses. The effects and their limits were checked in the documentation of Godot, Unreal, Unity or three.js; the page has the links and names what is only our own advice. After the last run only two costs (contact shade and screen-space reflection, both too low before) and the notes on sources changed.

**Fixed:** `lessons.py add` takes `--force 1` again, with a line in the self-test. *Why:* when the scripts learned to refuse unknown switches, this one was forgotten: the tool recommended it for a lesson that only looks known, and then refused it.

## 2026-12-27

**Added:** in `match-the-look` step 5 an order for building a new place, and the gain of an effect beside its cost. *Why:* the skill had an order for repairing only, and weather was in neither. The numbers (17, 14, 2) come from one film, one picture for each step; its camera moves a little, it is not a game, and each step was measured on top of the one before.

**Added:** a row about rain, snow and dust in `words.md`, and a warning about unlit materials. *Why:* rain lay over a dark street like white scratches. The drops did take the light of the lamps, but weak light counted almost as much as strong. The repair changed two things at once, the weight of weak light and the length of the streaks (0.63 times), so the numbers belong to both. Clear streaks are those more than 10% brighter than what lies behind them; three places in one game, one of them at 3.9 and so just under our aim of 4. The cost in the row is a guess.

**Added:** five lessons: dark materials that turn grey (`match-the-look`), things made at the moment of a cut, leftovers of the other ending, a camera for a pose that is held (`write-game-scenes`), a check that measured nothing (`measure-first`). They stand at the end of their pages, not in order of use. *Why:* each was found by looking at recordings, not by a test. Seen repaired in the running game: rain and coarse small models. Not seen yet: the new roughness, the ten earlier starts, the clean second ending, the camera for the held pose, and the camera check turning red.

**Added:** in `robot-playtest` a run that logs whether the goal or a landmark can be seen on the way, and one player without markers; in `open-world.md` a row for it, without a number. *Why:* nothing here measured it. The idea comes from a list of tips in a post, not from a measurement, and we found no source with a number.

**Not proven:** none of this has been tested on an agent. Apart from two sentences from documentation (unlit materials, 4%), it comes from one game, one film and one post.

## 2026-12-27, second round

**Added:** fourteen lessons. All come from one game, and each was seen there once. `write-game-scenes`: one row for each line before it is recorded, everything hangs on the times of words, who is in the picture when a line hits, a skipped line takes everything with it, a puzzle with more than one possible answer. `build-game-assets`: joint limits as a gate for every movement clip; for sound: the hardest lines first, and a film is judged only with its sounds. `tune-game-feel`: a chaser has to fit through, an alarm begins with somebody who saw something, four simulated players try the guards. `robot-playtest`: a pass names what it counted, and a robot names its own time limit. `split-game-work`: a round stops when the compile fails. *Why:* each cost a round of work, was said by a person, or fooled a test.

**Changed:** eleven lessons, because the same mistake came back or a result is there now: `write-game-scenes` 1, `build-game-assets` 3, `tune-game-feel` 4, `match-the-look` 10, `measure-first` 4 and 18, `robot-playtest` 3, `split-game-work` 5, 7, 12 and 13. The most important one is `split-game-work` 13: comparing dates finds old copies and not missing ones. 47 voices were missing in a game, because they had been copied with their old dates. After the dates the list and the content are compared now. `build-game-assets` 3 now holds for every object, not only for those that everybody knows by heart.

**Results for older entries:** the check for jumps of the camera did turn red with the check switched off (`measure-first` 18). The better look of the rain costs no time that we can measure (`match-the-look` 10).

**Added:** two rows without a source (trust G, our guess) in the page about stealth, and two rows in the page about Unreal. One of these two was read in the engine's code and not measured; it says so.

**Fixed:** `lessons.py`, `listen.py`, `playlog.py`, `starts.py` and `targets.py` stopped with a Python error when the last switch had no value (`playlog.py game.log --version`). They now say which one needs a value. The exit code was and is 1.

**Corrected:** one line in the skill `build-game-assets`. It said that comparing dates finds an export that never reached the game. It does not: the 47 voices had old dates. It now says dates, then list and content, as the lesson does. This corrects a fact and was not tested on an agent; no other skill was changed, because a change to what a skill asks for needs at least six test runs, and this round had three.

**Read by two test agents** who were asked to guess the game and to name what they did not understand. They found giveaways and seven faults in rules or checks, all repaired. The reading was not blind: their session showed the name of the project's folder.

**Not proven:** no lesson has been tested on an agent. Only simulated: the way of the chaser after the repair, and all four players who try the guards. Written, but not seen in a running game: faces and hands that hang on words, the pictures of the listener, most of the repaired movements.

## 2026-12-27, third round

**Added:** seven lessons. All come from one game, and each was seen there once. `robot-playtest` 18: switch off each rule alone, and what counts as a proof. `measure-first` 19: a measuring tool is tested against something it cannot have made itself. `tune-game-feel` 13: a camera that looks ahead adds the length of one picture, tested at 30 and at 100 pictures a second. `write-game-scenes` 24: the strain of the voice moves lids, brows and jaw. Sound 9 and 10: who may say a line, and never a sound by the score of a classifier. `split-game-work` 24: never wait for words in a log that people write.

**Changed:** eight lessons, because the mistake came back or a result is there now: `robot-playtest` 16, `tune-game-feel` 11, `build-game-assets` 4 and 14, `write-game-scenes` 4 and 8, `split-game-work` 5 and 23. The most important result: eleven rules were switched off one by one, and all eleven scenes failed. That proves nine of them. The other two scenes had failed with the rule as well. And one scene that counted wrongly had a correct red run without its rule, so switching off does not find a wrong count (`robot-playtest` 16).

**No skill was changed.**

**Not proven:** no lesson has been tested on an agent. Only calculated: the movement of the jaw. Written, but not seen in a running game: the repaired look-ahead of the camera, the test for speaker and voice, and the script that brings all changes in for real.

## 2026-12-27, two checks

**Added:** two tools, for two mistakes that came back although a lesson about them existed. A sentence was not enough.

- `split-game-work/scripts/shell.py` reads shell scripts (sh, bash, zsh) and is red in three cases: `set -e` with a pipe and without `pipefail`; `question && step || other`, where a failed step looks like a "no"; a waiting loop that looks for words in a log without `^`. A line that is right as it is gets `# ok: why`, and these lines are counted.
- `build-game-assets/scripts/tip.py` reads one line for each hit (clip, second, end of the tool, target) and is red above a limit, for a line it cannot read, for an expected clip that nobody measured, and for an empty list. It knows no engine: the game or the script that makes the clip has to write the lines.

**Based on:** 107 scripts of one game: 7 places found, one of them right as it was. 156 scripts of other people on one computer: 3 places. Two kinds of false alarm showed up there and are gone: a pipe inside the text of a message, and a row of steps with one honest message at its end. Each rule was switched off once to see whether the tool's own test turns red. One did not (a broken line between good ones, `tip.py`); the test was extended, and now all do.

**Changed:** `build-game-assets` 14, `split-game-work` 23 and 24 name the tools in their checks. **No skill was changed.**

**Not proven:** `tip.py` has only seen lines written by hand, none from a game. `shell.py` does not find a script that goes on after every failure because nothing in it ever stops. No agent has used either of them yet.

## 2026-12-27, fourth round

**Added:** six lessons, all from one game, each seen there once. `split-game-work` 25: no script takes the real project as its default folder. `robot-playtest` 19: an alarm for "stuck" asks for progress, not for movement. `measure-first` 20: a tool that measures a model cuts through its surfaces. `tune-game-feel` 14: below a slow walk, stand and take small steps. `write-game-scenes` 25: measure that somebody who only stands is alive. Sound 11: no single events inside a loop. Two rows on the Unreal page: walls put up while playing, and pictures that hold numbers.

**Changed:** thirteen lessons have a new case or a sharper check: `split-game-work` 5, `robot-playtest` 17, `build-game-assets` 3, 4, 12, 17, 20 and 22, `measure-first` 9 and 17, `tune-game-feel` 3, `write-game-scenes` 8, sound 7.

**No skill was changed.** The pages of `split-game-work` and `write-game-scenes` are full now (25): the next lesson there has to replace one.

**Not proven:** no lesson has been tested on an agent. Seen in the running game are only the faults with the wall put up while playing, the silent alarm, the short test behind the films, the wrong street name and the wrong word in a hint; none of their repairs has run there yet. Everything about clips, covers, voices, cameras on a plan and the start of the game was measured on files or calculated.

## 2026-12-27, fifth round

**Added:** two lessons from one game, each seen there once. `robot-playtest` 20: a new step of a mission belongs into every place that knows steps. `match-the-look` 15: what spreads grows while the camera looks at it.

**Changed:** ten lessons, most of them because a result is there now.
- Proven in the running game: all eleven rules of `robot-playtest` 18 (two scenes were repaired and tried again, all scenes passed twice; also `tune-game-feel` 11), the test that names what it counted (`robot-playtest` 16), and the test for speaker and voice has run without a wrong pair (sound 9).
- `build-game-assets` 14 and the text of `tip.py`: its first use in a game measured the middle of the tool against a place worked out from the same clip. That is a check of the place, not of the touch. The tool now says so.
- New cases or sharper checks: `measure-first` 12, `write-game-scenes` 4, 21 and 25, `split-game-work` 5.

**No skill was changed.**

**Not proven:** no lesson has been tested on an agent. Not run yet: the repairs for the pool, the clock of the test, the stiff listener and the camera that stays on things.

## 2026-12-27, sixth round

**Added:** four lessons from one game, each seen there once. `robot-playtest` 21: a tighter limit is tried along the robot's real path. `tune-game-feel` 15: the next clip of the whole body begins before the last one fades. `tune-game-feel` 16: help for a player who walks along something with a thing in the hand. Sound 12: prove that every line is played before you pay for it, and rehearse with silent stand-ins. Two notes on the Unreal page (Python scripts for the editor, one column of the profiler).

**Changed:** thirteen lessons have a result, a new case or a sharper check.
- Results from the running game: the alarm that asks for progress found its first real fault in the first film (`robot-playtest` 19). `tip.py` was red for the first time on a line from a game, 5.1 cm, and the fault was real: three places that should be one (`build-game-assets` 14).
- Explained: most of the long first picture at the start of a game (`measure-first` 17).
- New cases or sharper checks: `split-game-work` 17, `robot-playtest` 17, `build-game-assets` 2 and 16, `measure-first` 9, 11, 12, 18 and 19, `write-game-scenes` 24.

**No skill was changed.**

**Not proven:** no lesson has been tested on an agent. Only calculated so far: the robot's new way at the corner, the help along the line, the change between three clips that overlap, and the hand-over of a thing. The rehearsal ran on files; no real voice has been recorded yet.

## 2026-12-28

**Added:** `--help` and `-h` for all 12 tools: they print the first lines of the tool and end with 0, also where numpy and Pillow are missing. *Why:* people who find a tool type that first. Three tools answered with a Python error and one with "only .glb and .obj". No argument prints the same lines and still ends with 1, on purpose: a script that passes an empty list must not turn green.

**Added:** `check.py`, one check over all tools: help, no argument, and each tool's own `--test`. Before the change 0 of 12 tools passed it, now 12 of 12.

**Added:** six lessons from one game. `robot-playtest` 22: test the player who does nothing and the one who does not know the answer. `measure-first` 21: save test pictures without compression. `write-game-scenes` 15: show the claim and let the player choose what the hero says. `match-the-look` 16: draw a changed screen over a real picture first. `start-a-game` 9: confirm the words that carry the plan. Sound 13: one fixed gain and a limiter instead of an automatic leveller.

**Moved:** "Prove that every upgrade changes a number" from `write-game-scenes` 15 to `tune-game-feel` 17, where it fits better. No lesson was dropped.

**Changed:** eight lessons.
- Results from the running game: the robot's new way along the edge works, 4 of 4 edges and 0 alarms instead of 18 (`robot-playtest` 21), and the alarm stayed silent on that good run (`robot-playtest` 19).
- Corrected: a mark on a cover belongs where the tool goes through it, not at the tool's end (`build-game-assets` 14). The lesson had read as if target, end and mark should be one place.
- New cases or sharper checks: `measure-first` 2 and 18, `write-game-scenes` 1, 3 and 4.

**No skill was changed.**

**Not proven:** no lesson has been tested on an agent. Only drawn or planned so far: the new form of the talk in `write-game-scenes` 15 and the test for a prompt within 3 s in `robot-playtest` 22. What a person does not understand comes from one player.

## 2026-12-28, second round

**Added:** three lessons from the first build with a new hero. `match-the-look` 17: accept a person first in the view the player has all the time. `build-game-assets` 18: after you exchange a body, work out every number again that was fitted to the old one. `robot-playtest` 23: keep the test of a special case red until the game itself writes that the case happened.

**Added:** a row on the Unreal page: why a digital human can be bald at some distances and perfect from near.

**Changed:** three lessons. `write-game-scenes` 8: when a thing has moved, look through every camera that looks at it. `split-game-work` 5: a repair that a later change can undo may run again, and the checks run at the end of the whole chain. `measure-first` 4: a good file has to pass in the exit code too.

**New numbers:** the lessons about the world in `build-game-assets`, 18 to 24, are now 19 to 25. No lesson was dropped, and no skill was changed.

**Not proven:** no lesson has been tested on an agent. The cure for the missing hair was seen in the workshop, not in the game yet.

## 2026-12-29

**Added:** three lessons. `robot-playtest` 24: before a key that has two meanings, the robot asks for the same state that the game asks for. `match-the-look` 18: a dark plate behind every text that lies over the moving picture. `tune-game-feel` 18: a rule such as "the light falls on it" asks for a free line too.

**Added:** five rows on the Unreal page: small flat things that break up on a table top; a line test that asks too simple a shape; hair that stands beside the head after the person was hidden (open, no cure found); hair that stands out of the head after a jump; clips that are suddenly off after a person was imported again.

**Changed:** new cases or sharper checks.
- `robot-playtest` 4: one run through all steps before a person gets the build. The first one found two places where every single test had been green.
- `split-game-work` 9, 13, 14, 17 and 20: a copy for the person who plays; an old script on another computer; "saved True" under a failed login; a preview of shader text; a job that saved more than it had made.
- `measure-first` 9 and 19: draw the suspicion over the picture; repair one thing at a time; two things that fit each other can share one mistake.

**Result:** the hair that was missing at some distances is there in the game since the repair (Unreal page, `match-the-look` 17). The first cure for its white back had made it worse from the front.

**No lesson was dropped and no skill was changed.** No lesson has been tested on an agent. For one fault of hair there is no cure yet; its row says what was tried.

## 2026-12-29, second round

**Corrected, our mistake:** `tune-game-feel` 18 said that a test of the line had stopped a lamp from finding things through a shut door. It had not: the line began at the lamp, and the hand was already through the door. The lesson now says where the line has to begin, with the repair that was seen to work.

**Corrected, with a cure now:** the open row about hair on the Unreal page. It named the wrong trigger. The hair stays behind whenever a look-at turns the head, not only after the person was hidden. Short hair that hangs on the head bone instead of the skin stays on the head; the cause inside the engine is still not known, and the row says so.

**Added:** four lessons. `measure-first` 22: joining single pictures to a film without making it shorter than its sound. `measure-first` 23: everything back to the original before each trial, one change for each film. `measure-first` 24: when the cause stays hidden, build it without the failing part and write down that the cause is unknown. `robot-playtest` 25: a script walks through every order of choices and counts the endings.

**Added:** two lines on the Unreal page: settings marked read-only, and a local variable with the name of a class member.

**Changed:** new cases or sharper checks in `measure-first` 2 and 5, `split-game-work` 14 (a list of defaults that is one word in zsh) and `write-game-scenes` 15 (say what a second mistake costs, and turn grey what can no longer be chosen).

**No lesson was dropped and no skill was changed.** No lesson has been tested on an agent.

## 2026-12-29, third round

**Why this round:** a build had passed all its films and tests, and faults still turned up in places that nobody had looked at.

**Added:** five lessons. `robot-playtest` 15: list every prompt and everybody whom a scene lays, seats or carries, and tick only what a test or a film has shown. `measure-first` 25: look at the thing itself before you write "built" or "repaired". `tune-game-feel` 19: hide the hero's own head while the camera stands right beside it, with two limits. Page about sound, 14: when a line sounds too soft, check first that both its ends are there; 15: make everything anew that came from an old recording.

**Moved:** the switch for flashes from `robot-playtest` 15 to `match-the-look` 19, word for word. *Why:* the page about robots was full, and the switch belongs to the look.

**Added:** three rows on the Unreal page: a page fault whose log names the wrong texture, the cost of hit lighting in the reflections of Lumen, and a face that stays smooth for a second after a cut. The last one is compiled and not seen yet.

**Changed:** new cases or sharper checks in `robot-playtest` 4 (the last whole run starts what the player starts), `measure-first` 15 (how many good runs a rare crash needs) and 18, `split-game-work` 2, 12 (an importer refuses a name it does not know) and 13, `write-game-scenes` 4 and `build-game-assets` 16 (cloth of one trouser leg that hangs on the other).

**No lesson was dropped and no skill was changed.** No lesson has been tested on an agent.

## 2026-12-29, fourth round

**Why this round:** a shape was accepted from close pictures, and somebody who had not built it said no from afar. Tests outside the engine were green while the game showed the fault.

**Added:** four lessons in `match-the-look`. 20: judge a finished shape from every camera, against the owner's own sentence, by somebody who did not build it. 21: draw folds one by one. 22: let folds, dirt and shine run on over every edge. 23: paint shade and a seam into pale cloth close to skin. The cures of 22 and 23 have not been seen in the game yet.

**Added:** on the Unreal page a row about joints that the body's own blueprint moves after the clip, and two notes: y counts to the right, and what an MCP server in the editor is good for.

**Corrected:** two things that were open in the last round. `robot-playtest` 15: the line about somebody who has to lie has now been red before a repair and green after it. Unreal page: the pictures with and without hit lighting are compared.

**Changed:** new cases or sharper checks in `robot-playtest` 3 (the same action after a different one), `build-game-assets` 1, 4 and 16, `measure-first` 1, `split-game-work` 5, 7 (stop the program on the other computer before you free the lock) and 9 (a rule with numbers), `write-game-scenes` 1 and 4, and `match-the-look` 16.

**No lesson was dropped and no skill was changed.** No lesson has been tested on an agent.

## 2026-12-29, fifth round

**Why this round:** the owner of this library asked for a fixed rule: whenever a new 3D model is built from scratch, a reference picture is made first.

**Changed, two skills:** `build-game-assets` now says it before anything else: picture first, model second, always. Its step 1 was "pictures first" already; it now says how: a grey guide true to size, the picture drawn on it, the person's yes before building, the back drawn with the front attached, a list of what is not to be copied, and what to do without an image generator. Step 5 ends with picture and result side by side. `match-the-look` asks for the target before a model is built, not only before a light is touched.

**Added:** lesson 1 in `build-game-assets` (picture first) and lesson 24 in `match-the-look` (the grey guide). The old lesson 7 of `build-game-assets`, approve the bare shape before details, went into the new lesson 1 with its numbers; the old lessons 1 to 6 moved down by one.

**Not proven:** the change to the two skills was not tested on an agent, although CONTRIBUTING.md asks for that. It is the owner's decision. Of the three rooms and the coat behind the new lessons only one room is built so far.

## 2026-12-29, sixth round

**Why this round:** the owner of this library asked for a rule that a new game reads first: build the prototype without textures, play it, and only when it plays as expected begin with the looks.

**Changed, one skill:** `start-a-game` says it at the top, and step 4 is now one slice with three gates. A: it can be played from start to end in grey. B: the person who ordered it has played it with their own hands and said yes. C: it is finished. Before, the first slice was to have "real art, sound and menus" at once. The plan template has a row for each gate, with a place for who opened it and when.

**Tested:** the task `first-plan`, three runs with the skill as it was and three with the change (Claude Sonnet 5.6, one after the other). A stronger model (Claude Opus 5.6) then read all six plans without labels, in random order. The person has to play the grey version and say yes before work on looks begins: 0 of 3 before, 3 of 3 after. The small judge that the task uses by itself said 0 of 3 and 1 of 3; its votes disagreed with each other, and it also took the mark "one small piece first" from one plan that has it. A grey version from start to end was in all six plans already, so that half of the rule was not what was missing. The other tasks were not run again.

**Added:** lesson 1 in `start-a-game` (let the owner play in grey first; the old lessons 1 to 9 moved down by one) and lesson 25 in `match-the-look` (an old face under a lamp from the front).

**Changed, lessons:** new cases or sharper checks in `split-game-work` 5 (the compile that counts comes after the last merge) and 15 (repair the generator, not the file it writes), `robot-playtest` 4, 18 and 22 (choose the part to begin with; a switch that brings a fault about; a strip of pictures for a reader), `match-the-look` 20 (a yes that was taken back), `write-game-scenes` 24 and 25 (what reaches the face in the game; a pull inside a loop; blinks from four sources), sound 15 (a line made shorter needs a new mouth clip). On the Unreal page C4458 came back.

**Confirmed since the last rounds:** `match-the-look` 22 and 23: folds that run on over the edge and the painted collar have been seen in the game, and a reviewer accepted both.

**Not proven:** the start at any part for testers and the strip of pictures are written, not used yet. The painted shadows on the old face and the single gate for blinks have not been seen in the game.

## 2026-12-29, seventh round

**Why this round:** the owner of this library asked for a rule about characters: the body is generated apart from the face, and the head is an asset of its own.

**Added:** `build-game-assets/references/character-sheets.md`: a body sheet without a head and a head sheet, with one prompt for each, what to do when the tool draws a head all the same, and a check. Step 1 of the skill leads there.

**Based on:** the way of working of a film maker, linked on the page. Not measured by us on 3D characters yet; the page says so.

**Tested:** a new task, `character-sheets`, three runs with the skill as it was and three with the change (Claude Sonnet 5.6 as agent and as judge). The body is asked for without a head: 0 of 3 before, 3 of 3 after. The head alone from three sides: 3 of 3 both times. One of the three new answers still begins with a picture of the whole person to settle the design. The test shows that an agent follows the rule, not that the characters get better. The other tasks were not run again.

**Changed:** `robot-playtest` 22: the strip of pictures has been used once and found five places that a green log did not show.

## 2026-12-29, eighth round

**Why this round:** one evening on one game: whole runs of the robot, and remarks of the person who ordered the game.

**Added:** five lessons in `tune-game-feel`: a vehicle in four numbers before anybody changes it (20), signs on the screen of a game with a story (21), a camera measured from a picture of the game one wants to be like (22), hiding places, doors and carried bodies after every change of the camera (23), one route for a sign that shows the way (24).

**Changed, lessons:** new cases or sharper checks in `robot-playtest` 1, 4, 15, 16 and 22, `write-game-scenes` 12 and 17, `split-game-work` 2, 16 and 25, `measure-first` 4, 10, 13, 18 and 25, `build-game-assets` 13, `tune-game-feel` 4. Three rules got wider: read every caller of a shared question before you widen it (`split-game-work` 16), a script writes only when it is told "write" (25), and a standing pose is measured too (`build-game-assets` 13).

**Added, Unreal page:** collision boxes changed by a script and the walk map, a walk map that stays empty right after loading, lamps in lumens read as candela, how wide a passage has to be, sublevels in a commandlet, levels that are not really deleted, clearing ground by its pivot.

**Based on:** our own work. Each lesson says whether it was measured, simulated or only seen.

**Not proven:** the new numbers of the vehicle were calculated and then driven by a robot; how it feels to a person is open. The robot knows the way, so nobody has shown yet that a person finds it with signs that fade. The corrected standing pose has not been looked at in the game. No lesson of this round was tested on an agent.

## 2026-12-30, ninth round

**Why this round:** a person played the game of the last round by hand, after hints had been taken out, and somebody looked at its films two pictures a second. Both found faults that a robot with a green log had passed.

**Added:** eight lessons in `start-a-game` (11 to 18): a grey map of each place with what pulls the player on without a word; hints and notes kept apart; goals that name the aim and not the way; the log of a real player beside the robot's; a stranger who reads the mission; taking out the systems of an old idea; closing off a part of a world with a flood fill; tense moments that begin with the player's arrival. Lesson 25 in `tune-game-feel`: work of the hands shows its state, and a refused key gets an answer. Sound 16: how long sound alone holds a dark picture.

**Changed, lessons:** new cases or sharper checks in `robot-playtest` 1, 7, 15, 17, 19 and 24, `measure-first` 2, 4, 5, 8 and 25, `split-game-work` 12, 13, 15, 17 and 25, `write-game-scenes` 1, 4, 5, 9, 11 and 17, `build-game-assets` 5, 13, 17, 19 and 23, `tune-game-feel` 4, 9, 11, 21 and 23. `tune-game-feel` 9 got wider: every window at every screen size.

**Added, Unreal page:** textures that are not ready yet, test cameras with automatic exposure, `sys.argv` in editor ticks, collision lost when a mesh is imported again.

**Confirmed since the last round:** the corrected standing pose (`build-game-assets` 13) stands upright in three places of the game.

**Based on:** our own work, one game and one player. Each lesson says whether it was measured, simulated or only seen.

**Not proven:** most cures of this round are written and not played yet: the grey maps, the closed world, the new lock, the rule that keeps passers-by out of the shots. "No hints by default" is a choice, not a finding: the same player switched the hints on again after 75 s, where the room did not show what it wanted. No lesson of this round was tested on an agent.

## 2026-12-30, tenth round

**Why this round:** the owner of this library asked for a rule about everything that comes from outside, and a sentence of the last round was wrong.

**Corrected:** `start-a-game` 17 said that the flood fill begins "from every place where the game sets the player". Begun from all of them at once it proves nothing, because a place on the wrong side counts as reached. It begins at one place, and is done again for each other one.

**Added:** `start-a-game` 19: before a repository, plugin or skill from outside is used, ask whether the engine can do it already, then read all of it before anything runs.

**Changed, lessons:** new cases or sharper checks in `start-a-game` 11 and 16, `tune-game-feel` 12, `build-game-assets` 17, `measure-first` 15 and 25, `split-game-work` 14 and 16, `robot-playtest` 15.

**Not proven:** the first grey map found two faults on paper; the new way has not been played yet. The cure for walking diagonally was tried outside the engine only. No lesson of this round was tested on an agent.

## 2026-12-30, eleventh round

**Why this round:** one night in which a robot played, several people looked at its pictures, and eight areas wrote down what they had learned. Most of it was about things that no log reports: a black room, a figure that glides, a camera that looks at the wrong thing.

**Added, three pages:** [walking](plugins/vibe-game/skills/tune-game-feel/references/walking.md) (12 lessons), [light](plugins/vibe-game/skills/match-the-look/references/light.md) (11) and [film camera](plugins/vibe-game/skills/write-game-scenes/references/film-camera.md) (9). The first lines of the lesson pages lead there.

**Added:** `start-a-game` 20 to 25: where the player cannot get back from, zones in the code, a budget for waiting, a danger one can see, leaving out what nobody sees, moving a trial place into the game. Four traps on the Unreal page. Three rules in CONTRIBUTING.md about testing a skill.

**Changed, lessons:** new cases or sharper checks in `tune-game-feel` 18 and 25, `measure-first` 2, 4, 6, 13, 17 and 25, `robot-playtest` 7 (now also about levels), `split-game-work` 5, 12, 14, 15, 16, 17 and 25, `build-game-assets` 5 and 18, `write-game-scenes` 8, 11, 12, 13, 15 and 17.

**Not proven:** much of the walking page was measured in a test stand and not in the running game; each lesson says which. Loading people at the start against standing pictures is written, its number is still open. No lesson of this round was tested on an agent, and no skill was changed.

## 2026-12-30, twelfth round

**Why this round:** the morning after the last one. A robot played the new version, several people looked at its pictures, and many repairs of the night could be seen for the first time. Some held, some were half a cure, and one finding turned out to be wrong.

**Corrected:** `walking` 1 said 30 scenes and 11 limits. Counted, it was about 50 scenes and 17 limits, and some scenes were added between the runs. `film-camera` 8 advised to show a shut blind instead of a black screen; 11 s of it were only half a cure, so it now says to show the person who acts.

**Added, two pages:** [hiding](plugins/vibe-game/skills/tune-game-feel/references/hiding.md) (5 lessons on cover, guards and warning marks) and [clues](plugins/vibe-game/skills/write-game-scenes/references/clues.md) (6 lessons on what the player has to notice, compare and read). The first lines of the lesson pages lead there.

**Added:** `walking` 13 to 15 (held poses, one clip in two states, balance), `light` 12 to 15 (the way through a dark place, things on a wall, lamps near a speaker, paint beside paint), `film-camera` 10 to 13 (what must never be seen, somebody who changes places, the general camera, props seen close). Two traps on the Unreal page.

**Changed, lessons:** new cases or sharper checks in `walking` 1, 3, 6 and 10, `light` 2, 5, 7 and 9, `film-camera` 1, 3, 4 and 8, `measure-first` 4, 5, 8, 9, 11, 17 and 25, `robot-playtest` 4, 7 and 24, `split-game-work` 7, 10, 12, 13 and 17, `tune-game-feel` 19 and 25, `start-a-game` 23, `match-the-look` 18, `write-game-scenes` 15, 16 and 22.

**Confirmed since the last round:** loading clothes, hair and large pictures once at the start (`measure-first` 17) took the pictures that stood still while playing from 0.54 to 0.80 s down to at most 0.063. Four kinds of faults in walking, repaired on the test stand, are gone or fewer in the running game too; one new small slide came up that the stand had not shown.

**Not proven:** the new heights of cover, the full and even row with one empty place, the dimmed choices and the refreshed bones are written or calculated and have not been seen in the game yet. Each lesson says so. No lesson of this round was tested on an agent, and no skill was changed.

## 2026-12-30, thirteenth round

**Why this round:** two repairs that the last round called "not seen yet" were seen in the running game.

**Confirmed:** bones refreshed when the camera leaves the hero's eye (`tune-game-feel` 19 and the Unreal page), by one pair of pictures. Dimmed choices beside a recommended one at full light (`write-game-scenes` 15), measured in the picture; no player has been asked.

**Added:** `hiding` 6 to 8: a warning that begins when the player can look, a rule with the same shape as the light, several kinds of players sent through a moving danger before its code is written.

**Changed, lessons:** new cases or sharper checks in `measure-first` 5, `tune-game-feel` 21 and `write-game-scenes` 17.

**Not proven:** the three new lessons come from a calculation; the danger they speak of has not been built yet. No lesson of this round was tested on an agent, and no skill was changed.

## 2026-12-30, fourteenth round

**Why this round:** a danger that had only been calculated was built and played by robots, and other repairs of the night were looked at in the running game.

**Corrected:** `hiding` 6 described a danger that was fair by calculation. In the game its times were right and it was unfair all the same, because the player could not see it coming: nobody had asked the calculation what is in the player's picture. The lesson now asks for the danger itself in the picture, and `hiding` 8 says what three robots showed. `light` 6 said that a version that changes nothing rules out its cause; it now asks first whether that version ran at all.

**Confirmed:** the higher hedge hides a crouching robot (`hiding` 2), and the lid of leaves closes it for the player's camera (`hiding` 3), each in one run.

**Added:** `hiding` 9 (decoration that the code takes for cover), `clues` 7 (one meaning for each sign), `film-camera` 14 and 15 (the way into and out of a close-up, the strongest picture for the moment that pays off), `light` 16 to 18 (a dark figure before a lighter ground, lamp trials on the real thing, new colours in the darkest shot). One trap on the Unreal page.

**Changed, lessons:** new cases or sharper checks in `film-camera` 1, 2 and 8, `light` 12, 14 and 15, `match-the-look` 9, `measure-first` 18, 22 and 25, `robot-playtest` 4, 23 and 25, `split-game-work` 2 and 14, `tune-game-feel` 19, `write-game-scenes` 8, 16 and 21.

**Not proven:** the limits for a fair danger (3 s in the picture, 1.5 s from the first touch) are our own choice and have not been tried. The repairs for the close-up, the double use of a sign, the penalty and the grainy shadow are written or planned, not confirmed in the game. No lesson of this round was tested on an agent, and no skill was changed.

## 2026-12-30, fifteenth round

**Why this round:** the repairs of the last two rounds were looked at in the running game, three jumps of the camera were traced to their causes, and one of our explanations turned out to be wrong.

**Corrected:** `write-game-scenes` 16 said that a book was a checkerboard because only its pages had been loaded at the start. The book was loaded too, and the checkerboard stayed. The lesson now names what the engine's code says.

**Confirmed, one run each:** the face that stays in the picture through a silence (`film-camera` 15), one meaning for a struck line (`clues` 7), the passage that a penalty had dropped by mistake (`robot-playtest` 25), lighter paint behind a dark figure (`light` 16), a darker kerb (`light` 15), and lamps taken out of MegaLights against a coarse grain (Unreal page).

**Added, one page:** [a camera that jumps while playing](plugins/vibe-game/skills/tune-game-feel/references/play-camera.md) (5 lessons). The first lines of the lesson page lead there.

**Added:** `walking` 16 and 17 (a held foot at its limit, a hand that is too near), `hiding` 10 (no failure for what the player did not cause), `clues` 8 and 9 (what stays behind, when a text goes), `film-camera` 16 to 19 (gestures without their thing, extras with the same face, swaps in a running shot, a reaction over a cut).

**Changed, lessons:** new cases or sharper checks in `film-camera` 1, 11 and 15, `hiding` 6, `light` 1, 3 and 14 to 18, `walking` 3, `measure-first` 9 and 13, `robot-playtest` 9 and 25, `split-game-work` 8, 10, 15 and 17, `tune-game-feel` 25, `write-game-scenes` 10, 14, 16 and 20.

**Not proven:** the repairs of the camera jumps, of the held foot and of the reaching hand were tried outside the engine only. The cure for the passer-by, the stains along a seam and the reaction over a cut are written or planned. No lesson of this round was tested on an agent, and no skill was changed.

## 2026-12-30, sixteenth round

**Why this round:** a new version of the game was played by robots and looked at picture by picture, and the camera was set free, so that the player can look at the hero from every side.

**Corrected:** `write-game-scenes` 16, a second time. Three causes for a grey checkerboard were named, each was repaired, and the checkerboard stayed. The lesson now says what the game itself wrote down, and to stop guessing after the second wrong guess. `light` 18: the weak light that was to help dark hair changed nothing one could see. `split-game-work` 10 no longer guesses why a job took nine minutes: with two threads for two cores it takes seconds.

**Confirmed in the running game:** the way into and out of a close-up (`film-camera` 14), extras without twins (`film-camera` 17), two camera jumps and the cut at the end of a film (`play-camera` 2, 3 and 5), the held foot after a stop (`walking` 16), the reaching hand (`walking` 17), and the times of a calculated danger (`hiding` 6).

**Added, one page:** [clothes](plugins/vibe-game/skills/build-game-assets/references/clothes.md) (4 lessons). The first lines of the lesson page lead there.

**Added:** `play-camera` 6 to 9 (what a cure for a jump does to the picture, the height of the head, a view that turns all round the hero, the view from the front), `hiding` 11 to 13 (a grid instead of one point, what stands above the cover, a near miss that explains itself), `film-camera` 20 (new prop, old camera), `light` 19 to 21 (a change of shadows, the hero from the front at night, a lawn), `sound` 17 (one button for each voice). One row on the Unreal page.

**Changed, lessons:** new cases or sharper checks in `build-game-assets` 20, `clues` 8, `film-camera` 1 and 18, `hiding` 8 and 10, `light` 5, 6, 14 and 17, `match-the-look` 15, `measure-first` 5, 9, 11, 13, 15, 18, 24 and 25, `robot-playtest` 4, `split-game-work` 6, 7 and 23, `walking` 2 and 6, `write-game-scenes` 5 and 20. The page on the camera while playing has a wider title.

**Not proven:** the cures for the checkerboard, for the camera inside a prop and for cover that shows the hero are written or decided, not seen in the game. The light for the face, the light for the hair, the lawn and the taken-in jacket were judged in test pictures or not at all. No lesson of this round was tested on an agent, and no skill was changed.

## 2026-12-30, seventeenth round

**Why this round:** a new version of the game passed its whole test run, six repairs of the last round were looked at in the running game, and several helpers prepared the next version at the same time.

**Corrected:** `light` 18, a second time. The weak light for dark hair did nothing because it shone 31 cm behind the person, and the workshop had copied the mistake. We had blamed the low camera. Set right, it still does not help in the game, where the chin is raised. `light` 20: the strength that was right in the workshop was too weak in the game.

**Confirmed in the running game:** the camera moved out of a new prop (`film-camera` 20), the view from the front in a small room, with the second cure (`play-camera` 9), a weak light for the face at night (`light` 20), and an uneven lawn (`light` 21).

**Added, three pages:** [hands that hold, carry and touch somebody](plugins/vibe-game/skills/build-game-assets/references/hands.md) (9 lessons), [houses and gardens from outside](plugins/vibe-game/skills/match-the-look/references/outside.md) (4) and [many changes, one project](plugins/vibe-game/skills/split-game-work/references/patches.md) (6). The first lines of the lesson pages lead there.

**Added:** `clothes` 5 to 9 (loose cloth, a towel and a bandage; the page has a wider title), `play-camera` 10 and 11 (a rule with a memory, a lamp that shines where one looks), `hiding` 14 and 15 (seen means lit, the light of a guard goes first), `walking` 18 (a key pressed during a movement), `light` 22 (a warm lamp on a hidden hero), `film-camera` 21 and 22 (how a thing came into a hand, speech and a hand at the mouth), `sound` 18 (capitals for a voice service), `clues` 10 (told, never shown). One row on the Unreal page.

**Changed, lessons:** new cases or sharper checks in `build-game-assets` 4, 5, 6, 12 and 17, `film-camera` 1 and 13, `hiding` 8, 9 and 12, `light` 12, `match-the-look` 1, `measure-first` 4, 5, 9, 10, 18, 23 and 25, `robot-playtest` 7, `split-game-work` 5, 7, 9 and 11, `start-a-game` 4, `write-game-scenes` 1 and 17.

**Not proven:** everything on the page about hands and the new lessons about cloth was checked on files or in the workshop, not in the running game. The outer walls of the house are planned, not built. The new rule for "seen", the guard's light and the hero on one knee are built and have not been played. The grey checkerboard still shows for one picture when a test begins at that step. No lesson of this round was tested on an agent, and no skill was changed.

## 2026-12-30, eighteenth round

**Why this round:** the first scenes of the next version were filmed in the running game, a house and a hedge were finished as a trial, and many clips for hands were made and measured.

**Corrected:** `light` 22. A hidden hero glowed orange, and by calculation two warm lamps were the cause. With whiter lamps the back is as orange as before at the same spot, so that was not the cause, or not alone. `write-game-scenes` 16 and one row on the Unreal page: the grey checkerboard lasts exactly one picture, not half a second. Half a second had been the distance between our test pictures.

**Confirmed in the running game:** a key is shown before somebody uses it (`film-camera` 21), a bank note changes hands in view (`film-camera` 16, `hands` 6), the lamp of a guard goes first and then the guard (`hiding` 15), one near lamp stands out from a terrace, no longer two equal ones (`light` 12; whether it leads a player is not tested).

**Added:** `hands` 10 to 17 (showing a sheet, a telephone at the ear, a greeting, limits for a search, the shape of fingers, from hand to hand, speaking with a thing in the hand, what is in the air), `outside` 5 to 7 (dirt, a new skin before an old wall, a hedge with depth), `patches` 7 to 9 (numbers from the one who makes the thing, old checks, a frozen copy), `hiding` 16 and 17 (eyes and lamp of a guard, ways that the player should not take), `film-camera` 23 and 24 (the last movement of a near shot, the place of a watcher), `walking` 19 (shoulders), `clues` 11 (a clue in a line and in a thing).

**Changed, lessons:** new cases or sharper checks in `film-camera` 20, `hands` 4, 8 and 9, `light` 1, 3, 11 and 13, `measure-first` 4, 5, 11 and 18, `outside` 1, `split-game-work` 12, 14, 16, 17 and 21.

**Not proven:** most of the page about hands was checked on files. The house and the hedge are a trial, and their cost has not been compared. The faster lamp of the guard, the guard at the gate, the two black pictures and the resting hand before a cut are written or built, not seen in the game. No lesson of this round was tested on an agent, and no skill was changed.

## 2026-12-30, nineteenth round

**Why this round:** a whole script was read by fresh readers, a film with choices in it was built, a power cut stopped the second computer in the middle of a queue, and a new version of the game was played through and filmed.

**Confirmed in the running game:** a bandage that is fitted to the right hand lies well (`hands` 8), what the light falls on is seen (`hiding` 14, six robots), a guard now stands where an open gate had been left empty (`hiding` 17). In the trial level new walls and hedges cost less than the old ones (`outside` 7).

**Added:** three pages. `write-game-scenes/references/readers.md`: spoken lines, tested with fresh readers (10 lessons). `write-game-scenes/references/choices.md`: choices inside a film (7). `split-game-work/references/queue.md`: a queue of jobs on a second computer (6). On the older pages: `hands` 18 to 25, `outside` 8 to 11, `hiding` 18 to 20, `patches` 10 to 12, `light` 23 and 24, `clothes` 10 and 11, `walking` 20, `film-camera` 25, `clues` 12, `sound` 19, and three rows on the Unreal page.

**Changed, lessons:** new cases or sharper checks in `hands` 1, 3, 7, 8 and 10, `hiding` 8, 14 and 17, `light` 7, 11, 17 and 19, `outside` 1, 2, 5 and 7, `patches` 8 and 9, `measure-first` 4, 9, 18 and 25, `robot-playtest` 18, `split-game-work` 14 and 17, `sound` 3, 13 and 18, `walking` 12 and 14, `clothes` 7, `clues` 3, `film-camera` 9 and 24, `match-the-look` 14, `build-game-assets` 12.

**Not proven:** the readers were all sessions of one model, and nobody has compared them with people. The film with choices, the new grips, the strip of cloth, the beam of the hand lamp and the even flash were checked on files, by calculation or in drawings, not in the running game. No lesson of this round was tested on an agent, and no skill was changed.

## 2026-12-30, twentieth round

**Why this round:** a page of advice on talks was tested with and without it, a version of the game went out, and the shots after being caught were seen in the game.

**Added:** `readers` 11 and 12 (testing a guide, what a line reminds of), `choices` 8 (a gesture that waits), `clues` 13 to 15 (an excuse for a liar, a pose that speaks, one word in a handwriting), `hiding` 21 (who saw the player), `light` 25 (a flash), `patches` 13 (when a build is ready), and one row on the Unreal page about hair that comes and goes.

**Changed, lessons:** new cases or sharper checks in `readers` 1 and 3, `choices` 5 and 7, `film-camera` 25, `patches` 9 and 10, `hands` 3 and 16, `build-game-assets` 4 and 17, `outside` 5, `measure-first` 18 and 25, `split-game-work` 15 and 21.

**Not proven:** the page of advice is not in this library yet, and its judge asked the same questions that it teaches. The flash, the sizes for the hair and the changed word have not been seen in the game. No lesson of this round was tested on an agent, and no skill was changed.

## 2026-12-30, a tenth skill

**Added:** `people-in-crime-stories`, a guide for the people and the dialogue in a crime story, with a page on how people talk and a page of eight things from old books to look up.

**Why:** scenes written by an agent were correct and dead: the clue came first, everybody had the same first idea, and people talked like information.

**Based on:** old trial reports, stories and essays, three of the books read whole, and small blind tests. The present text ran once, two scenes with it and two without: 8 and 7 out of 10 against 4 and 6. The page on talk ran once, three talks with it and three without: 6 of 48 lines failed against 19 of 47. A second judge, asked only which talks they would rather go on listening to, put the three with the page first.

**Tried and left out:** the eight things from old books as a part of the guide (one of two scenes borrowed a person from them), and a sentence "after an answer that surprises, the next line is about that answer" (it worked in two of three talks, and we had asked for all three beforehand).

**Not proven:** one brief and one judge for each count, and writers and judges were all AI models. The first judge of the talks asked the same two questions that the page teaches. The guide and its page on talk were never run together. It is not shown that it makes plots better or more different. There is no task for it in `evals/` yet. After the tests two expressions were reworded, and the notes on tests, links and sources were added; nothing else in the guide.

## 2026-12-30, twenty-first round

**Why this round:** a day of repairs before a new version: new solid things in finished places, hands at a lock and in a drawer, new voices for finished scenes, and several checks that had been green for the wrong reason.

**Added:** two pages. `measure-first/references/checks.md`: checks that can be trusted (15 lessons). `build-game-assets/references/tools.md`: hands at work on doors, drawers and tables (11). On the older pages: `sound` 20 to 22, `clues` 16 to 18, `play-camera` 12 to 14, `patches` 14 to 16, `hiding` 22 and 23, `choices` 9, `queue` 7, and one row on the Unreal page about names that end in a number.

**Changed, lessons:** new cases or sharper checks in `readers` 11, `film-camera` 1, 13 and 20, `write-game-scenes` 6, 10 and 20, `clues` 5, `sound` 7, 15 and 19, `measure-first` 5, 9 and 16, `robot-playtest` 3 and 17, `split-game-work` 5, 10, 16 and 17, `patches` 1 and 8, `light` 4, 11 and 15, `match-the-look` 18, `start-a-game` 15, `build-game-assets` 1 and 5, `play-camera` 7.

**Not proven:** most of the hands at work, the camera at the shut door and the lamps were checked on files, by calculation, in trials or in test runs, not judged in the finished game. That slow pictures in one window come from another program is a suspicion. No lesson of this round was tested on an agent, and no skill was changed.

## 2026-12-30, twenty-second round

**Why this round:** an evening on which somebody played a version for real, while test films of the next one were made and looked at.

**Added, lessons:** `checks` 16 to 18 (where a number was measured, proof for a correction, "cannot tell" as an answer), `tools` 12 and 13 (reach and speed of a hand, worked out before anything is built), `queue` 8 and 9 (look where the result should lie, make sheets where the pictures are), `choices` 10 and 11 (a film that can start at any moment, a line that moves), `play-camera` 15 (a door that is the way on).

**Changed, lessons:** new cases or sharper checks in `start-a-game` 14, `tune-game-feel` 4, `write-game-scenes` 9, `play-camera` 14, `hands` 5, `clothes` 9 and `measure-first` 5.

**Not proven:** the cures of `choices` 10 and `play-camera` 14 and 15 have not been seen in the game yet, and the new rules in `tune-game-feel` 4 and `write-game-scenes` 9 have not been tried. Reach, speed and the distance for two people were worked out. No lesson of this round was tested on an agent, and no `SKILL.md` was changed.

## 2026-12-30, twenty-third round

**Why this round:** a version was finished, and somebody who had not read the list of known faults looked at the whole run. Most of what they found had passed every test. The other lessons come from the repairs of the same evening.

**Added, lessons:** `checks` 19 to 24 (numbers compared over releases, limits that ask for what the eye wants, new cases, searches instead of examples, the phase of a limit, how often a fault appears), `clues` 19 and 20 (a picture understood within a second, an outline for what has to be found), `hiding` 24 and 25 (the braking distance, what the other guards do), `tools` 14 to 17 (emptying a hand, fingers at several tilts, the thumb, a waiting hand), `clothes` 12 and 13 (a tear that was only painted, no sharp paint on stretched cloth).

**Changed, lessons:** new cases or sharper checks in `robot-playtest` 7, `split-game-work` 2 and 14, `checks` 3, 4 and 15, `patches` 7, 10 and 11, `play-camera` 13, `hiding` 6 and 21, `light` 14, `film-camera` 25, `build-game-assets` 17, `hands` 3 and `sound` 20.

**Seen in the game for the first time:** the cures of `choices` 10 and `play-camera` 15, each in the pictures of one robot run. No player has tried them.

**Not proven:** the cures of `hiding` 21, 24 and 25, `light` 14 and `clothes` 13 have not been seen in the game yet. `tools` 15 to 17 were checked on files and in the workshop only. No lesson of this round was tested on an agent, and no `SKILL.md` was changed.

## 2026-12-31, twenty-fourth round

**Why this round:** several faults had gone through many passed runs: a camera that fell into the hero's back at shut doors, and a tool of the test robot that did hardly anything for three builds. The other lessons come from preparing new scenes on the same night.

**Added, pages:** `robot-playtest/references/what-robots-miss.md` (6 lessons) and `write-game-scenes/references/film-shots.md` (9 lessons).

**Added, lessons:** `play-camera` 16 to 18 (looking ahead, a second counter for the camera, a glide past the head), `checks` 25 (where the largest value lies), `clues` 21, `tools` 18 to 25 (who carries what, heavy and flat things, two hands, gloves), `walking` 21 (did they arrive?), `sound` 23, `queue` 10, `outside` 12.

**Changed, lessons:** new cases or sharper checks in 30 others: `measure-first` 9, 16, 20 and 21, `checks` 3, 7, 11 and 19, `split-game-work` 19 and 23, `patches` 1, 10 and 14, `build-game-assets` 4, `tools` 6, 12 and 15, `hands` 6, `clothes` 9 and 13, `sound` 6, `light` 14 and 19, `start-a-game` 22, `tune-game-feel` 15, `hiding` 21, `play-camera` 14, `write-game-scenes` 8, `choices` 7 and `clues` 16.

**Changed, `shell.py`:** it is now also red for `$name:a` and `$name[v]` in a zsh script, where zsh changes the text, mostly without an error. *Why:* this trap came back a second time. Tried on 696 of our own shell scripts it gave no false alarm there, and with the trap planted at the end of the 691 that zsh may run it found both forms in 690. In the last one the script gives `v` a value itself, so the second form is taken as meant.

**Seen in the game for the first time:** the cures of `hiding` 21, `play-camera` 14 and `clothes` 13 and the new lamp colour of `light` 14, each in the films of one robot run. No player has tried them.

**Not proven:** the cures of `play-camera` 18, `walking` 21, `clues` 21, `hiding` 24 and 25 and `film-shots` 2 to 4, 8 and 9 have not been seen in the game yet. `tools` 18 to 25 were checked on files, by reading or in the workshop only. No agent has used the new check of `shell.py`. No lesson of this round was tested on an agent, and no `SKILL.md` was changed.

## 2026-12-31, twenty-fifth round

**Why this round:** a night with many jobs on one shared computer. A cure that a replay had called good did nothing in the film, a compile said "Succeeded" without the changed file, and a job that computed nothing held the shared computer for half an hour.

**Added, pages:** `measure-first/references/replays.md` (6 lessons), `build-game-assets/references/library-models.md` (7), `build-game-assets/references/clips.md` (7), `match-the-look/references/lamps.md` (7) and `tune-game-feel/references/tasks.md` (4).

**Added, lessons:** `queue` 11 to 20 (waits and locks that end, words of success, clearing, mirrors), `patches` 17 to 23 (checkers, orders, generators, trial compile), `play-camera` 19 to 24 (letting go, the other shoulder, a closed test), `film-shots` 10 to 15, `what-robots-miss` 7 to 9 (a key that marks a fault, rules that the robot never triggers, branches), `clues` 22, `clothes` 14, `outside` 13. On the Unreal page two notes for the compiler and one row about exposure.

**Changed, lessons:** new cases or sharper checks in 18 others: `play-camera` 18, `film-shots` 5 and 8, `film-camera` 9, `choices` 4, `tools` 18, `hands` 19 and 24, `what-robots-miss` 6, `checks` 12, 14 and 18, `measure-first` 13 and 16, `split-game-work` 9, 10 and 23 and `patches` 8. The row about small leaves on the Unreal page has a second case.

**Seen in the game for the first time:** the cure of `play-camera` 18 (it explains two of the four cases that are gone), the order of `film-shots` 8 and the camera places of `film-shots` 5, each in the films of one robot run. No player has tried them.

**Not proven:** the cures of `play-camera` 20 to 24, `lamps` 3 and 4, `tasks` 1 to 4, `film-shots` 10, 11, 13, 14 and 15, `film-camera` 9, `clues` 22, `choices` 4, `tools` 18, `clothes` 14 and `outside` 13 have not been seen in the game yet, and the camera cure behind `play-camera` 20 failed there at two doors. `clips` 4 and 5 were tried on files only. The second case of the small leaves (`lamps` 1, Unreal page) is still being tried, and the answer to `replays` 2 is still to come. No person has used the key of `what-robots-miss` 7. No lesson of this round was tested on an agent, and no `SKILL.md` was changed.

## 2026-12-31, twenty-sixth round

**Why this round:** the films of the next version showed which cures of the last round work. A camera rule worked and took the light away from the thing that it was made for, and the test said PASS.

**Added, lessons:** `replays` 7 to 12 (what a replay leaves out, its questions, its numbers, the old state, places where nothing should change, a test camera inside a wall), `lamps` 8 to 12 (a carried lamp close to a thing, soft values, finding the lamp behind a dark patch), `clues` 23, `what-robots-miss` 10, `clips` 8 and 9, `queue` 21 and 22, `film-shots` 16, `patches` 24. On the Unreal page three rows about shadows.

**Changed, lessons:** new cases or sharper checks in `replays` 1, 2 and 4, `play-camera` 11, 21 and 22, `tasks` 1 and 4, `what-robots-miss` 4, `measure-first` 3, `split-game-work` 2, `light` 13 and 23, `lamps` 1 and 3, `film-shots` 15, `clothes` 14, `clips` 7, `queue` 6, 12 and 13 and `patches` 10. The recipe in `queue` 12 now ends the whole process group of a job, and not only its script.

**Seen in the game for the first time**, each in films of robot runs: `play-camera` 22, `tasks` 1 and 4, `lamps` 1, 3 and 8, `clips` 7 to 9, `film-shots` 15 and 16, `clothes` 14 and `clues` 23.

**Not proven:** `lamps` 9 to 12 come from calculations and a test level. A cure for the door of `play-camera` 21 comes with the next round. No player has tried any of it. No lesson of this round was tested on an agent, and no `SKILL.md` was changed.

## 2026-12-31, twenty-seventh round

**Why this round:** most of the time of one night went into finding causes, not into cures. Several first explanations fitted the picture and were wrong.

**Added, a page:** `measure-first/references/causes.md` (12 lessons), from a fault in a picture to its cause.

**Added, lessons:** `what-robots-miss` 11 to 14 (things that only another choice shows, still pictures from a list, when a line of the log is written, the pictures after a cut), `film-shots` 17 to 20, `clues` 24 and 25, `tasks` 5 (two leaves, one door), `play-camera` 25 (the camera at a doorway), `replays` 13 and 14, `lamps` 13 to 15 (lamps that the player can walk up to), `outside` 14, `queue` 23, `patches` 25, `library-models` 8 and 9, `clips` 10 to 13 (holds near a face), `sound` 24 (the real sound in automatic films). On the Unreal page nine rows (refused materials, a thin sheet with two sides, teeth on edges, the first picture after a cut) and two notes.

**Changed, lessons:** new cases or sharper checks in `film-shots` 13, `play-camera` 15 and 20, `checks` 3, 7, 8, 18 and 20, `measure-first` 3, 5 and 16, `split-game-work` 7, `clips` 9, `patches` 8 and 15 and `queue` 14, 18 and 20.

**Seen in the game**, in films of robot runs: `causes` 2, `tasks` 5, `lamps` 13 and 14, `outside` 14, `clips` 12, `film-shots` 13, `clues` 24, and five of the nine cures on the Unreal page (the usage flag, the thin sheet, the teeth, the old pose, the head beside the body). `play-camera` 25 was measured in one film: better than before, and short of our goal.

**Not proven:** the cause of the hiccup in `measure-first` 16, the strip of light in `play-camera` 15, the new hold of `clips` 9 and 10 in the game. `film-shots` 19 and 20 come from drawings. No player has tried any of it. No lesson of this round was tested on an agent, and no `SKILL.md` was changed.

## 2026-12-31, twenty-eighth round

**Why this round:** a finished version was watched as a whole at 8 pictures a second, one half by each of two readers, and somebody who had not written it named what sounded wrong. Both ways found faults that every check had passed.

**Added, lessons:** `what-robots-miss` 15 to 19 (watching a whole recording, which hand did it, the line that was missing in the log, a calm and a hasty robot, twins of pictures), `choices` 12 and 13 (words after a change of the rules, lines without words), `readers` 13 and 14 (the big sentence, chains of full stops), `sound` 25 (stops inside a sentence), `film-shots` 21 to 23, `lamps` 16 and 17, `clips` 14, `walking` 22 and 23, `causes` 13, `queue` 24 and 25. On the Unreal page one row (a face burnt white after a cut).

**Changed, lessons:** new cases or sharper checks in `what-robots-miss` 9 and 14, `choices` 6, `film-shots` 1, `write-game-scenes` 10, `lamps` 12, `light` 23, `clips` 5 and 6, `walking` 1, 3, 6, 17 and 21, `measure-first` 18, `hiding` 3, `play-camera` 14 and 17, `queue` 11, 15 and 22, and `patches` 1, 8 and 11, and one row on the Unreal page.

**Seen in the game:** the hand on the drawer of `clips` 14, in one film of a robot run.

**Not proven:** the cures of `play-camera` 14, `walking` 23, `film-shots` 21, `choices` 13, `what-robots-miss` 18 and of the burnt face are built or written and not seen in the game yet. The numbers of `what-robots-miss` 17, `hiding` 3 and `lamps` 16 and 17 come from trial films and trial pictures. `film-shots` 22 comes from drawings. Nobody has listened to the takes of `sound` 25 or to the joined lines of `readers` 14 in the game. No lesson of this round was tested on an agent, and no `SKILL.md` was changed.

## 2026-12-31, twenty-ninth round

**Why this round:** a scene was turned down and found anew in another way, a film was worked out on paper before its place was built, and a new walk was measured in the game.

**Added, two pages:** `write-game-scenes/references/new-scenes.md` (7 lessons), finding a scene before you write it, and `write-game-scenes/references/film-plan.md` (9 lessons), planning a film before its place is built.

**Added, lessons:** `readers` 15 (a reader who is really blind), `choices` 14 (a name that changes late), `walking` 24 and 25 (stopping by the front foot, being put down somewhere else), `what-robots-miss` 20 and 21 (a way for every goal, old and new in one picture), `causes` 14, `replays` 15 and `lamps` 18. On the Unreal page one row (a video inside a film).

**Changed, lessons:** new cases or sharper checks in `walking` 4, 7, 16 and 23, `what-robots-miss` 14 and 15, `play-camera` 24, `clues` 12 and 15, `sound` 18, `patches` 1, 8 and 21, `queue` 20 and `build-game-assets` 4 and 12, and one row on the Unreal page (a face burnt white after a cut).

**Seen in the game:** the feet of `walking` 23, measured in films with the same keys before and after.

**Not proven:** everything in `film-plan` is worked out on paper, and that film is not built. `new-scenes` comes from one scene, with language models as players and readers. `walking` 24 was measured on the test stand. The cures of `walking` 25, `what-robots-miss` 20, `lamps` 18 and of the burnt face are not seen in the game yet, and the video row on the Unreal page is not tried. No lesson of this round was tested on an agent, and no `SKILL.md` was changed.

## 2026-12-31, thirtieth round

**Why this round:** the new walk of the last round met stairs, doors, walls and a jump, in the game and on the test stand, and the films of the next build answered several open questions.

**Added, two pages:** `tune-game-feel/references/stairs.md` (7 lessons), steps, edges, jumps and landings, and `tune-game-feel/references/limbs.md` (8 lessons), arms, legs and bodies that the code moves after the clip.

**Added, lessons:** `what-robots-miss` 22 to 24 (who was in the picture, another hand on the mouse, one decision instead of two), `replays` 16 (a cure on a recorded way), `film-plan` 10 (all pieces through the lenses of the film), `library-models` 10 (a bake without test pictures).

**Changed, lessons:** new cases or sharper checks in `walking` 1, 3, 4, 22 and 25, `tune-game-feel` 19, `play-camera` 14 and 18, `what-robots-miss` 5, 6, 8, 15, 18 and 20, `replays` 15, `causes` 2, `film-plan` 2, `film-shots` 4, `lamps` 18, `patches` 2 and 11 and `queue` 15, and one row on the Unreal page (a face burnt white after a cut).

**Seen in the game:** `stairs` 1 (the way up), 3 and 5 (not the crouched fall) and `limbs` 3 and 4, each in one film after the cure, or in two. From the last round the cures of `walking` 25, `what-robots-miss` 20, `lamps` 18 and of the burnt face.

**Not proven:** `limbs` 2 and 5 to 8, `stairs` 4, `what-robots-miss` 24 and `replays` 15 and 16 come from a test stand or a replay. `limbs` 1 was cured at one door and changed nothing at another. The slower run of `stairs` 2, the cures of `walking` 4 and `play-camera` 14 and 18 and the head of `tune-game-feel` 19 are not seen in the game yet. No lesson of this round was tested on an agent, and no `SKILL.md` was changed.

## 2026-12-31, thirty-first round

**Why this round:** a finished video ran in the game for the first time, a second reader watched a whole run, and two guesses from our own notes turned out wrong.

**Corrected:** the row on the Unreal page about a video inside a film. The call that it named does nothing with the usual player on Windows. And `limbs` 1: the hand at the second door was no fault, the hero was not in the picture.

**Added, lessons:** `clothes` 15 and 16 (the joints that the engine sets, black patches on cloth), `lamps` 19 to 21 (a lamp for one person, a weak lamp close to somebody, glowing things after a new exposure), `causes` 15 (a line that the old log could not have).

**Changed, lessons:** new cases or sharper checks in `limbs` 1 and 3, `stairs` 5 and 6, `walking` 16, 23 and 24, `replays` 4, `checks` 4, `causes` 10, `what-robots-miss` 14, 15 and 22, `build-game-assets` 16, `patches` 13, `split-game-work` 2 and 6 and `queue` 18.

**Not proven:** that the other video player keeps the time. What is new in `limbs` 1 and 3, `stairs` 5 and 6, `walking` 16 and 24 and `replays` 4 comes from a test stand, and `walking` 23 is worked out. `clothes` 15 and 16 were seen in trial pictures and not in the game. The cure of `lamps` 19 is built and not seen in the game yet, and `lamps` 20 and 21 are worked out. No lesson of this round was tested on an agent, and no `SKILL.md` was changed.

## 2027-01-01, thirty-second round

**Why this round:** one night with several rounds of repairs, each filmed right after it. Some cures that stood here as "not seen yet" have now been seen, and two cures that had passed on a test stand failed in the game.

**Added, two pages:** `split-game-work/references/releases.md` (11 lessons), changes that wait or come out again and recordings that many read, and `write-game-scenes/references/film-cuts.md` (10 lessons), cuts, talk cameras and the order inside one picture.

**Added, lessons:** `limbs` 9 to 16 (two hands at two handles, when a hand lets go, drawing a door shut, gestures that wait for the arrival, loads), `clips` 15 to 19 (far reaches, laying a patient down, climbing), `film-plan` 11 to 14, `lamps` 22 to 24, `outside` 15 and 16 (rain on glass), `library-models` 11 and 12, `causes` 16 and 17, `stairs` 8, `tasks` 6, `clothes` 17 and `what-robots-miss` 25. Six new rows on the Unreal page.

**Confirmed since the last round:** the second video player keeps the time exactly (Unreal page), the lamp for one person leaves no oval on the wall (`lamps` 19), and a fall looks right (`stairs` 5).

**Changed, lessons:** new cases or sharper checks in `limbs` 2 and 3, `walking` 21 and 24, `tune-game-feel` 14, `play-camera` 3 and 20, `clips` 4 and 14, `what-robots-miss` 4, 14 and 16, `replays` 8, `checks` 18, `light` 23, `match-the-look` 1 and 17, `sound` 1, 6 and 10, `write-game-scenes` 9 and 16, `film-shots` 19 and `split-game-work` 17.

**Not proven:** each lesson says for itself how far its proof goes. *simulated* means a test stand or a drawing, and "read in the code" means that nobody has seen it. No lesson of this round was tested on an agent, and no `SKILL.md` was changed.
