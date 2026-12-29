---
name: start-a-game
description: Use when someone has an idea for a game, asks for a new game, a game plan, a design document, a prototype or a vertical slice, or when a game project has no written targets yet. Works for any engine and any kind of game.
---

# Start a game

A plan is ready when every promise in it can be checked on a running build. "Tight controls" cannot be checked. "Jump leaves the ground within 50 ms of the button, measured by a script" can.

**Play it grey first, make it beautiful later.** A game begins as a prototype: one mission that can be played from start to end with plain boxes, stand-in figures and placeholder voices. The person plays it with their own hands. Models, faces, clothes, light, textures and final sound begin after their yes, not before. The gates are in step 4.

## 1. Look before you plan

1. What did earlier games teach? If the `learn-from-this-game` skill is there, run its `lessons.py find` with the kind of game and the engine.
2. Open [references/kinds/README.md](references/kinds/README.md) and read the page nearest to the idea (two pages for a mix).
3. Open [references/looks/README.md](references/looks/README.md) and pick two or three looks that could fit.
4. If [references/engines/](references/engines/) has a page for the engine, read it. It lists traps, not basics. For how to use an engine, read its current documentation.

## 2. Ask three questions at most

Kind of game, look, and where it must run (engine, weakest machine, frames per second). Offer the pages by name, your recommendation first, one line each on what it costs.
If the person wants no questions, or cannot answer now, choose yourself and list each choice under "Chosen for you" in the plan.

## 3. Write PLAN.md

Copy [references/plan-template.md](references/plan-template.md) and fill in every part. Then put the same targets into `targets.json` (format in the `measure-first` skill), so that a script can judge each build.

Three rules for the numbers:
- Each has a way to measure it **in a running build**, and a person or script that does it.
- Each says where it comes from: `source` (with link), `measured` (by whom, where), `guess`, or `choice` (your own taste). Most first numbers are guesses. Say so; a guess marked as a guess is good work.
- Ten to twenty targets. More are not read.

## 4. One slice, three gates

Choose the smallest piece that shows the whole game: one place, one person or enemy, one task from start to end. Nothing else is widened before it has passed all three gates. Write them into the plan, in this order:

| gate | what is there | who opens it |
|---|---|---|
| **A. It can be played** | the whole slice from start to end in grey: boxes, stand-in bodies, placeholder voices and signs | the robot plays it 3 times without help |
| **B. It plays well** | the same grey slice, repaired after each round of play | **the person who ordered the game**, with their own hands: a yes to every line of the list below. No robot and no tester can say it for them |
| **C. It is finished** | real models, faces, clothes, light, textures, sound and menus | the targets in numbers, and someone who did not build it finishes it without a question |

What the person checks at gate B, as far as the game has it, with a number wherever one can be measured (`tune-game-feel`):
- from key to movement: start, stop, turn
- jump and climb
- camera on foot, indoors and in a car
- what the other characters notice, and how they react
- does the player know where to go, what to do and why?
- where do they wait, and where would they stop playing? How long did it take?

Before gate B one single picture or one short clip may settle the style. All other work on looks starts after it.

**Make playing cheap,** or nobody plays: a start at every part of the mission; a robot that plays it through before a person gets it (`robot-playtest`); a picture every few seconds with the current goal written on it. Somebody who does not know the solution reads these pictures and says what they would do next.

**How it goes wrong:** one coat, one face, one building can always look better, and every repair finds the next one. All helpers are busy, and after days nobody knows whether the game is fun. The sign: more messages about skin and cloth than about what the player does. Then stop the work on looks and go back to gate B.

Gate C in numbers, for example:

> Slice: 5 minutes, one mission. Gate: 18 of 18 targets pass, the robot plays it 3 times without help, 20 of 20 starts are good, and someone who did not build it finishes it without a question.

Test the riskiest idea even before gate A, in the smallest bench that can show failure (a flat floor, one moving body, no art). If it fails, the plan changes while it is cheap.

## 5. Hand over

Show the person: the game in two sentences, the slice, when they will play it in grey, the three riskiest points, and which numbers are guesses. Then build with `measure-first`.

## Mistakes others already made

Before you start, read the bold lines in [references/lessons.md](references/lessons.md) and use the checks of the two or three that apply.
