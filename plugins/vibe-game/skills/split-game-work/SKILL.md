---
name: split-game-work
description: Use when more than one agent, subagent or person works on the same game at once, when planning who does what (art, code, levels, sound, tests), when agents overwrite each other's files or report things that turn out untrue, or when heavy jobs like builds, renders and tests block each other.
---

# Split game work

More hands help only where the work does not touch. Start with one; add a helper for a job that can be described in ten lines and checked in one.

## The brief

Copy this and fill every line. A helper knows only what is written here.

```
Goal in one sentence:
Done when (numbers):
How to measure it:
Files you own (nobody else saves them, you save no others):
Read first:
Known already / tried and failed:
Hard limits (which one wins if two cannot both be true):
Machine: where heavy jobs run, how many cores, longest job (the starter script ends it after that time; a limit in words gets broken):
Report: result, before/after numbers, CHECKED, NOT CHECKED, files changed
```

If a helper shows by arithmetic that the order cannot be fulfilled, that is a good result. Change the order.

## Rules that prevent most accidents

1. **One owner per file.** Others send the owner the exact change.
2. **A change arrives whole or not at all**: as a patch that checks that its base is unchanged and refuses to run twice.
3. **One place installs**, after reading all new messages. Code and data go together; the game prints both versions at its start.
4. **One lock for the heavy machine**, always taken in the same order. Heavy: builds, renders, bakes, game runs, anything over 4 GB of memory. Never on the computer somebody is working at. The script that starts heavy jobs reads the state file itself and refuses while a build is running.
5. **Jobs under ten minutes.** Longer ones are cut into parts that can be looked at. After an hour of silence, ask.
6. **Decisions go into one file** with date and time. Two orders disagree: the helper stops and asks which is newer. A second short file says what is in which build and what is frozen until when.
7. **Nobody approves their own work.** At each milestone somebody who did not write it reads the whole change, and each finding is reproduced or rejected.

## Believe reports by their "not checked" list

"Done" without numbers goes back. "Works in my simulation" is written down as exactly that until it was seen in the game. When a generated file changes, compare it with the last one item by item: only what was meant to change may differ.

## Mistakes others already made

Before you start, read the bold lines in [references/lessons.md](references/lessons.md) and use the checks of the two or three that apply.
