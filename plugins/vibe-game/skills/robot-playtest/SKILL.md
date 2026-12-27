---
name: robot-playtest
description: Use when a game build needs testing, before saying that a level, mission, quest or whole game works or can be finished, when writing a bot, smoke test or automated playthrough, when tests are green but players get stuck, when counting crashes, or before a release.
---

# Robot playtest

A robot that helps itself proves nothing. The story going on is not the same as the player being able to do it.

## The robot

It uses the same inputs as a person: keys, sticks, clicks. It never sets positions, opens doors or finishes steps by itself. It writes one log line for each event:

```
ROBOT START <version>
ROBOT STEP find_key
ROBOT DONE find_key
ROBOT STUCK open_door  30 s, wall ahead, next point 4 m left
ROBOT END
```

When it does not get on, it says why every few seconds, and gives up with `STUCK`. If a skip is needed so that the rest can be tested, it writes `SKIP`, `FORCED` or `TELEPORT`, and **the run is red**.

Paths such as `scripts/...` start at this skill's folder.

`python3 scripts/playlog.py game.log --slow 90 --version 12` judges the log: every step played, no help, end reached, no errors, nothing slower than allowed, written by build 12. A log in which nothing was played is red. `--expect TEXT` names the variant you ordered; without that text in the log the run is red.

## Read the test before you trust it

Before you believe a green test somebody else wrote, open it and answer:
1. Does it move the player by input, or set positions?
2. What happens after its time-out? "Go on" means every blocked door is hidden.
3. Is there an order of steps in which the game cannot be finished: a key behind its own door, a tool that arrives after it is needed?
4. Can it fail at all? Break the game once and see.

Say clearly which of the two is wrong, **the game or the test**; often it is both.

## The runs, before you say "it works"

| run | how often |
|---|---|
| whole game or slice, start to end, without help (a game without an end: until a fixed goal, such as 20 minutes or level 10) | 3 |
| start directly at each step or level, with empty pockets | once each |
| the last step before every cutscene, then the scene to its end | once each |
| every use that opens a fixed view, from straight in front and from both edges of its radius | once each |
| every cutscene and every action of the hands, recorded at 30 pictures a second | once each, looked at as a strip around every cut, start and stop |
| the way to each goal: is the goal, or a landmark beside it, in the picture (inside the frame, line free, not hidden by dark or fog)? | once each; share of the way, and the longest stretch in seconds without it |
| the fastest possible player, who runs past everything | once |
| "what if the player ...": goes back, takes another way, dies in the middle, opens the menu during every action | once each, pass or fail per point |
| nothing at all: title, menu and pause for 3 minutes each | once |
| `python3 scripts/starts.py 20 --timeout 60 --ok-text "ready" -- <start command>` | 20 starts |
| the **release** build on a machine without your tools | once |

## What the robot cannot see

- Whether a thing can be seen at all. The robot finds it by position. For every clue, mark or sign the player must see to go on, one picture proves that it is visible.
- Whether a thing is drawn where it really is. The robot aims by the data. For everything the player has to hit, clean or pick up, one picture with the tool on the spot.
- Real keyboard, mouse and gamepad, in a real window, through every menu: once by hand.
- Whether it is fun, readable or beautiful. Let it save one picture per step and look at them at full size: tools held upside down never appear in a log.
- Quiet moments. Let one robot just walk around.
- People. Five players who get no help; write down minutes and tries per section. Repair a section when the middle value is far over the plan. Let one of them play with all markers and hints off. Where they go wrong, let the world show the way or warn first (a river, a gap in the trees, a light, paler water near the shore), and only then add a marker or a text.

## The report

```
Played: 9 of 9 steps, 3 runs, 0 times helped, end reached
Starts: 20 of 20 good (the true failure rate can still be up to 14%)
Not tested: gamepad, more than 40 minutes in one go
Verdict: can / cannot be finished, because ...
```

## Mistakes others already made

Before you start, read the bold lines in [references/lessons.md](references/lessons.md) and use the checks of the two or three that apply.
