---
name: learn-from-this-game
description: Use before starting a new kind of work in a game (first character, first cutscene, first shop), after a bug, a rejected result, a correction by a person or a finished milestone, when the same mistake comes back, or when someone working on a game asks to remember this, to learn from it, or to improve these skills.
---

# Learn from this game

A lesson helps only if it is found at the right moment, and a mistake is really over only when something fails by itself the next time.

## The loop

Paths such as `scripts/...` start at this skill's folder.

1. **Before new work: look.** `python3 scripts/lessons.py find door camera` shows what is known already. Name the two or three lessons that apply and use their checks.
2. **After a mistake: find the cause first**, repair it, prove the repair.
3. **Write one lesson**, as short as this:
   ```
   python3 scripts/lessons.py add --rule "Count twenty starts, not one" \
     --why "4 of 10 starts crashed; the first three had been fine" \
     --check "20 starts, 0 crashes" --scope "any game, crash" --from measured
   ```
   The rule says what to do. The reason has a number. The check can be done by somebody who was not there.
4. **Same mistake again?** `again L012 "what happened"`. A sentence was not enough. Turn it into something that fails by itself (a test, a limit in the build script, an assert, a log line that stops the round), then `auto L012 "command"`.
5. **After each milestone:** `report`. Known mistakes that came back should fall from game to game. If they do not, the lessons are not read or the checks are not run: repair that before you write more lessons.

Strongest first: impossible by construction > a check that runs in every round > a slot in a template > a sentence.

## What is worth a lesson

Yes: it cost more than half an hour, a person had to say it, or it fooled a test. It would happen again in another game.
No: names and places of this one game, things the engine's manual says, opinions without a case. Nobody reads a long book: when `find` returns ten hits, merge or `retire` some.

## Where it is kept

`~/.game-lessons/lessons.jsonl`, for all your games. It is outside this library on purpose: an update replaces the library's folder. For a team, set `GAME_LESSONS` to a file inside the project.

## Give back to the library

When a lesson helped in two games, others can use it:
1. Write the names of your games, characters, people, firms and computers into `~/.game-lessons/private.txt`, one a line.
2. `python3 scripts/lessons.py export lessons.md L003 L017` refuses to write if it finds one of them, an address, a path or a key. It cannot know everything (a repository, a plot, a place), so read the text once more yourself.
3. A change to a **skill** also needs a test: a small task that goes wrong without the change. Run it at least three times with and three times without. Keep the change only if the results are better, and put both numbers into the pull request.

Ask the person before anything leaves their computer.
