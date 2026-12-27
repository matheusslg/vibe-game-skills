---
name: measure-first
description: Use when changing or judging anything in a game that people describe in words - too slow, laggy, floaty, too dark, too hard, stutters, "feels off" - when tuning, optimising or fixing it, when comparing two builds or settings, or before saying that a game change works or helped.
---

# Measure first

Every complaint becomes a number, every change is judged by the same number, and the check stays in the project.

## The round

1. **Turn the words into a number.** "Floaty" → time in the air, time from top to ground. "Laggy" → ms from button to first movement. "Too dark" → share of the picture under 4% brightness; with people in the picture, also the brightness of faces and hands and of their edge against the background, each by itself.
2. **Measure the running game as it is.** Write a small script that runs the real game code from outside. Do not read the answer from the constants: smoothing, frame order and collision change it.
3. **Write the target**, and whether it comes from a source, a measurement, a guess or your own choice.
4. **List what could break.** Levels that need the old jump, doors sized for the old body, saves, the other weapon. Measure these too, now, before the change.
5. **Change one thing.** Measure again in the same way. If a number got worse or something in the list broke, go back.
6. **Leave the check behind.** The script stays in the project with its limits, prints pass or fail, and the report names the command that runs it. Otherwise the next change is judged by feeling again.

## The report

Always this table, then two lines:

| what | before | after | target | |
|---|---|---|---|---|
| button to first movement | 83 ms | 17 ms | <= 50 ms | pass |

> Checked: <what, how many times, on which machine or in which script>
> Not checked: <what nobody has seen or measured yet>

A row without "before" is not finished. "Not checked" is never empty.

## Tools

Paths are relative to this skill's folder. All need only Python 3.

- `python3 scripts/targets.py check targets.json numbers.json` : wanted, before, now, verdict. Not measured counts as failed. Keeps a history; warns when something passed last round and fails now.
- `python3 scripts/ab.py run.csv` : what one thing costs, from one run in which it was switched on and off. Refuses comparisons that cannot be fair.

`targets.json`: `{"targets": [{"name": "jump.delay_ms", "max": 50, "from": "guess", "how": "node tools/measure_jump.js"}]}`. `numbers.json`: `{"jump.delay_ms": 17}`.

## When a measurement lies

Most wrong conclusions come from a wrong measurement, not from wrong thinking about it. Before you believe a number, go through this list:

| trap | what to do |
|---|---|
| Two runs with different settings, picture size, place or build | Read size, settings and build number from the log of **both** runs first. If they differ, the difference is not the answer: say "not comparable" and give no saving. |
| Two separate runs, all equal | They can still differ by more than the thing you test. Switch it on and off inside **one** run: 16 to 30 switches, 2 to 4 seconds each, mixed order. With 8 a real difference is often missed. |
| One long average | Loading, shader building and the first seconds are in it. Leave them out and say how much you left out. |
| Average frames per second | Average milliseconds, and give the slowest 1% too. |
| A window nobody sees, a remote session | Its timing is not real. Judge stutter on a real screen. |
| The change never arrived | Read the setting back from the running game. |
| The check cannot fail | Break the game on purpose once. The check must report it. |
| "0 failures" | Say of how many. 0 in 20 still allows 14%, 0 in 5 even 45%. |
| The worst value looks absurd | Look at that very moment before you repair anything: the zero point may be wrong. |
| Old picture, old build | Write build number and time into every test picture and log. |
| A calculated value | It is a first guess. Measure once in the game, correct once. |

One trace is better than three guesses: when the cause of something slow is unknown, record where the time goes before you change anything.

## Mistakes others already made

Before you start, read the bold lines in [references/lessons.md](references/lessons.md) and use the checks of the two or three that apply.
