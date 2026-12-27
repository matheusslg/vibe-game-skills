---
name: tune-game-feel
description: Use when controls, jumping, shooting, hitting, driving, camera or menus feel floaty, stiff, sluggish, slippery, weak or unfair, when someone asks for juice, snappier or tighter controls, when setting the first values for movement or combat, or when difficulty needs tuning.
---

# Tune game feel

Feel is timing. Timing can be measured, and then argued about.

## The round

1. **Name the moment** the player complains about: pressing jump at the edge, landing a hit, taking a corner.
2. **Measure it by driving the real game code** with scripted key presses, one step at a time: ms from press to first change, to full effect, and back to rest. Constants lie; smoothing and frame order add their own delay.
3. **Compare with the starting numbers** in [references/feel-numbers.md](references/feel-numbers.md). They are starting points for a first try, not laws.
4. **Before you change anything, measure the room for error in what depends on it.** Jump → levels, car speed → corners, damage → length of fights. "Can still be finished" is not enough: a perfect search finds a way that no person finds. Let a simple player (runs on, presses a little early or late, short and long presses, at least 50 variants) try each level, and count how many get through **before and after**. No level may get harder without you saying so.
5. **Change one group** (delay, or height, or fall), measure, let a person try it. Two versions side by side, order unknown to them, say more than one opinion.
6. **Keep the script in the project**, next to the game code, with the agreed numbers as limits, and tell the person its name and how to run it. A measurement that is thrown away has to be invented again next week.

The report is the before/after table from `measure-first`, with one row for each level: "simple player gets through: 42 of 63 before, 45 of 63 now".

## Where to look first

| complaint | usual cause | measure |
|---|---|---|
| sluggish | smoothed input, slow acceleration, long wind-up without a sign | ms to first movement, ms to 90% of full speed |
| floaty | same gravity up and down | time up, time down, height in body lengths |
| "I pressed it!" | no late jump at an edge, no early press before landing, one-frame windows | both windows in ms |
| slippery | long braking way | distance and ms from full speed to rest |
| weak hits | nothing changes at the moment of the hit | ms of pause, camera movement, sound, reaction of the target: all in the same frame |
| unfair | the danger cannot be seen in time | ms between first sign and damage, against about 250 ms human reaction plus the time to move |
| too hard, too easy | nobody measured | tries per section, for five people or a few hundred simulated runs |

## Always

- The same result at 30, 60 and 144 pictures per second. Test it; anything counted per frame instead of per second is wrong at two of them.
- An action that is interrupted (hit, menu, restart) finishes or begins again. Interrupt each one once.
- Every hint on the screen names something that works from where the player stands.
- Every upgrade changes a number the player can notice. Print it before and after buying.
- A switch for shaking, flashes and motion blur. In virtual reality leave out camera shake, camera kicks and pauses of the whole picture: they make people sick. Use sound, controller vibration and the target's reaction.
- Turn-based and text games: the same questions, other units: turns, words, seconds until the player has understood what changed.

## Mistakes others already made

Before you start, read the bold lines in [references/lessons.md](references/lessons.md) and use the checks of the two or three that apply.
