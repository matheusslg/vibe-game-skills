# <name of the game> - plan

## 1. The game in two sentences
Who the player is, what they do again and again, what makes them want one more round.

## 2. Chosen for you
Everything decided without asking, one line each, with the reason. Easy to overrule.

## 3. Loops
| length | what the player does | what they get for it |
|---|---|---|
| 10 seconds | | |
| 5 minutes | | |
| one evening | | |

## 4. Targets
At least ten. The same list goes into `targets.json`.

| what | number | how it is measured in a running build | from (source + link, measured, guess, choice) |
|---|---|---|---|
| time from button to first visible movement | <= 50 ms | script feeds a key press into the game loop, counts steps until the position changes | guess |
| settings that arrived (picture size, quality, build number) | exactly as asked for | the running game writes them into its log at the start; the script compares | choice |
| | | | |

Cover: controls, camera, difficulty, pace (time to first action, longest wait), look, sound, speed on the weakest machine, load time, crashes, length.

## 5. The look in numbers
Target picture: <file>. Not adjectives: average brightness, share of nearly black area, brightest 1%, strength of colour, shares of the main colours, fine detail (all from `look.py` in `match-the-look`), size of the hero on the screen in % of its height, number of colours or triangles if the style limits them.

Known by heart: people, hair, trees, plants, street objects. Source of each (professional asset, own build, scan):

## 6. Budgets
| | limit | weakest machine it must hold on |
|---|---|---|
| time per picture (ms) | | |
| memory (MB) | | |
| triangles or sprites in view | | |
| download size (MB) | | |

## 7. The slice
One piece: place, people, task, length in minutes. Nothing else is started before gate C.

| gate | what must be true | opened by, date |
|---|---|---|
| A. It can be played | the whole slice from start to end in grey boxes, with stand-in bodies and placeholder voices; the robot gets through 3 times without help | |
| B. It plays well | **you** have played the grey slice with your own hands and said yes to: movement, jump and climb, camera, what the others notice and do, clear goals, waiting, length | |
| C. It is finished | real models, faces, clothes, light, textures, sound; in numbers: | |

Before gate B there is no work on looks, except one picture or short clip that settles the style:

## 8. The robot player
A script that plays the slice from start to end through the same inputs as a person. It writes one log line for each step. **A skipped, forced or teleported step is a failure**, and so is a step that never ends. What it cannot judge (fun, feel, beauty) and who judges that instead.

## 9. Riskiest first
| what could make the game impossible or dull | smallest test that shows it | when |
|---|---|---|

## 10. Not now
What we leave out, so that the slice gets finished.

## 11. State of the builds
Only if more than one agent or person works on the game: one file per project, kept by one of them, newest build first, every entry with its time. Everybody reads it before reporting something as missing, and again right before every heavy job.

| build | state (in the source, built, tested) | what is in it, since when | frozen until when |
|---|---|---|---|
