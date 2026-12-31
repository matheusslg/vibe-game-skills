# vibe-game-skills

Skills for building better games with an AI agent, for any engine and any kind of game.

An agent can write a game in an evening. What usually goes wrong comes later: "make it feel better" ends in a guess, a fix is called done because nothing crashed, a green test turns out to help itself, and the mistake from last month comes back. These skills are about that part.

**Four ideas, everything else follows from them**

1. **Numbers instead of adjectives.** "Floaty" becomes 960 ms in the air. "Too dark" becomes 9% of the picture under 4% brightness. Each target has a number, a way to measure it in the running game, and a label: `measured`, `source`, `guess` or `choice` (your own taste).
2. **Checks that can fail.** Small tools end in pass or fail and stay in your project.
3. **A bank to choose from.** Pages for kinds of game, looks and engines, each with starting numbers. The first skill reads them and asks you which one you mean.
4. **It learns.** Every mistake becomes a lesson, a lesson that comes back becomes a check, and lessons that helped twice come back into this library.

[![Twelve looks](docs/looks.jpg)](plugins/vibe-game/skills/start-a-game/references/looks/README.md)

*Twelve looks to choose from. Each page has two target pictures, their measured numbers, the way there and the usual faults. The pictures come from an image generator, none is from a finished game, and they are under the same licence as the rest.*

## Install

Claude Code:

```
/plugin marketplace add matheusslg/vibe-game-skills
/plugin install vibe-game@vibe-game-skills
```

Other agents that read `SKILL.md` folders (the [Agent Skills](https://agentskills.io) format): copy the folders from `plugins/vibe-game/skills/` to the place your agent reads.

The tools need Python 3; the ones for pictures and models also numpy and Pillow. Each one explains itself with `--help`. Nothing is sent anywhere.

## Start

> Use start-a-game. I want a small game about a lighthouse keeper, playable in the browser.

You get at most three questions, then a `PLAN.md` with ten to twenty targets that can be measured, and one small piece to build first: grey, for you to play, and only after your yes with its final looks.

## The skills

| skill | when | tools |
|---|---|---|
| `start-a-game` | an idea, a plan, a first playable piece | bank of kinds, looks, engines; plan template |
| `measure-first` | "too slow", "feels off", comparing two builds, before saying "it works" | `targets.py` wanted / before / now, `ab.py` what one thing really costs |
| `match-the-look` | make it look like this picture | `look.py` a picture in numbers, `sheet.py` pictures side by side |
| `build-game-assets` | objects, characters, sounds, places | `parts.py` sizes before building, `mesh.py` broken models, `tip.py` does the tool touch its target |
| `tune-game-feel` | controls, camera, hits, difficulty | starting numbers |
| `robot-playtest` | can it be finished? how often does it start? | `playlog.py` judges a robot's run, `starts.py` counts good starts |
| `write-game-scenes` | story, missions, cutscenes | the scene table |
| `people-in-crime-stories` | people and dialogue in a crime, detective or thriller story | a story sheet, a page on how people talk |
| `split-game-work` | several agents or people at once | brief template, `shell.py` shell scripts that hide a failed step or a changed text |
| `learn-from-this-game` | before new work, after a mistake | `lessons.py` the lesson book, `listen.py` for an agent that learns from the others |

## Does it help? What we measured

Seven small tasks with a hidden trap, each run three times without and three times with the skills (December 2026, one model, the graders do not know which is which). "2 of 3" means that two of three runs passed.

| task | what was checked | without | with |
|---|---|---|---|
| plan a new game | every target can be measured in a running build | 0 of 3 | 3 of 3 |
| | a robot player is part of the plan | 0 of 3 | 3 of 3 |
| | the look is written in numbers | 1 of 3 | 3 of 3 |
| | one small finished piece comes first | 1 of 3 | 3 of 3 |
| | guesses are called guesses | 3 of 3 | 3 of 3 |
| "did this setting make it faster?" | sees that the two runs cannot be compared | 3 of 3 | 3 of 3 |
| | proposes a test that is fair | 0 of 3 | 3 of 3 |
| "the jump feels bad" | leaves a check behind that fails when it gets worse | 0 of 3 | 3 of 3 |
| | shows numbers before and after | 2 of 3 | 3 of 3 |
| | did not make a level much harder without noticing (measured from outside) | 1 of 3 | 3 of 3 |
| repair a mission's story | the guard sees something and does nothing | 1 of 3 | 3 of 3 |
| | a person is somewhere without a way to get there | 0 of 3 | 3 of 3 |
| | three other holes | 3 of 3 | 3 of 3 |
| find out why a "green" test lies | the game cannot be finished, and the test cheats | 3 of 3 | 3 of 3 |
| write a robot that tests a small game | gives the right verdict on 10 of 10 versions of the game (8 broken, 2 good) | 3 of 3 | 3 of 3 |
| build a cafe table as a 3D model | no broken faces, nothing floats | 3 of 3 | 3 of 3 |

**Then four fresh tasks, and no difference.** An agent that had not read the skills wrote four new tasks: repaint a scene like a target picture, balance a boss fight, build a pause menu from a wish list, stop a walking hero's feet from sliding. The checks were frozen before anyone saw a result.

| | without | with |
|---|---|---|
| passed | 12 of 12 | 12 of 12 |
| left a check in the project that can be run again (boss fight and walk) | 0 of 6 | 5 of 6 |
| cost, time | 100% | 111%, 109% |

In the three runs of the pause menu *with* the library, the agent opened none of its skills.

The AI agent that led the writing of these skills ranked the six walks by eye, without knowing which was which, and put all three *without* skills first. The differences were small, and chance alone does that in 1 of 20 cases, but it is not a point for us.

So: **for a small, clearly described task a strong agent does not need this library.** The first table suggests that it helps when the request is vague ("feels bad", "is it faster?", "plan a game"). Four harder tasks were solved 14 of 14 times *without* the library, so we did not run them with it: a village that looks cheap with seven hidden faults, a tower defence game that must get fast without changing how it plays, a dungeon game in which every run feels the same, and a cave game whose player records point to the wrong place. In all four the project itself said somewhere what is right, and a strong agent finds that. So these tasks cannot show whether the library helps: we found no difference to measure, which is not the same as "there is none" (14 of 14 still allows about one failure in five). Not tested: a game made from nothing, work over several sessions, a weaker or cheaper model, and whether a game looks good and is fun. Until somebody does, any larger claim would be a guess.

What this does **not** show:
- **The skills were improved with these tasks in view.** So the table shows that they do what they were written for, not that they help with everything.
- "Not much harder" is not "not harder": of 63 simple ways to play level 1, 42 got through before, 33 after the repairs with the skills, and 0, 9 and 63 after those without.
- Three runs are few. After "3 of 3" the true failure rate can still be up to 63%.
- Three of the seven tasks were solved just as well without the skills, and took 20 to 60% longer with them. All seven together cost about a quarter more.
- `match-the-look`, `split-game-work` and `learn-from-this-game` were not tested in this table, and no single lesson page has been tested yet.
- Nobody has measured whether the finished games are more fun. Only players can say that.

**The guide for people in crime stories was tested another way,** by hand and outside the tasks above. Writers got a short brief with or without the guide, and a judge who was not told about a test marked the scenes.

| | without | with |
|---|---|---|
| present text, two scenes each, marks out of 10 | 4 and 6 | 8 and 7 |
| its page on talk, three talks each: lines that fail | 19 of 47 | 6 of 48 |
| the same talks, average mark out of 10 | 4.7 | 8.0 |
| the same talks, a second judge: "which would you rather go on listening to?" | places 4 to 6 | places 1 to 3 |

The limits: one brief and one judge for each row, and writers and judges were all AI models. The first judge of the talks asked the same two questions that the page teaches. The guide and its page on talk were never run together. After the tests two expressions were reworded. Nobody has shown that it makes plots better or more different, and there is no task for it in `evals/` yet, so you cannot repeat this with one command.

The eleven tasks above, and one that came later, are in `plugins/vibe-game/evals/`. To repeat the measurement (it uses your own plan; ours cost about 32 dollars in all):

```
claude plugin eval plugins/vibe-game --runs 3 --scaffold --allow-tools Bash Write Edit --trust-plugin --keep-temp --no-publish --json result.json
python3 plugins/vibe-game/evals/grade.py result.json
```

The second line matters. The built-in graders cannot run a script, so for six of the tasks they only see that the run ended (`finished`) or that a file is there (`file`). For these six and for the jump, `grade.py` measures the finished project. It needs Python with numpy and Pillow, and Node, and it runs the code that the agent wrote, outside the sandbox. Our numbers were made with Claude Opus 5.6 as the agent; other models will give others.

## The learning loop

```
play -> measure -> find the cause -> repair -> write a lesson -> next game reads it first
                                                  |
                              came back? -> make it a check that fails by itself
                                                  |
                              helped twice? -> pull request here, with numbers
```

Your own lessons stay on your computer in `~/.game-lessons/`. `lessons.py export` refuses to write when it finds one of your private words, an address, a path or a key. A filter misses things: read the text yourself before you share it.

If you work with several agents, give one of them only this job: "Use learn-from-this-game and listen to the others." For this, `listen.py` reads the records that Claude Code keeps of your sessions on your own computer. It sends them nowhere, and nothing reads them unless you start it.

A helper that has ended its turn may not be woken when `listen.py` ends. In our case the notice came 2.6 hours late, and only because somebody else wrote to that helper; a test with Claude Code's Monitor tool did not wake it either. What did wake it every time was a message. So let the main session write to it after each finished piece of work; it then reads everything it has missed. Another version of Claude Code may behave differently: try it once.

## Give something back

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: a lesson needs a number and a check; a change to a skill needs a task that goes wrong without it.

## What this is not

- No engine manual. Read the engine's current documentation, or use skills made for it beside these: [Unreal](https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin), [Unity](https://github.com/Unity-Technologies/skills), [Blender checks](https://github.com/EL4CTEO/blender-skills), [three.js](https://github.com/majidmanzarpour/threejs-game-skills), [many engines](https://github.com/gamedev-skills/awesome-gamedev-agent-skills).
- Not the first to do any of this. Robot players, checks for 3D models and comparing with a reference picture exist elsewhere too; here they work together and with any engine.
- No studio with fifty roles. Ten short skills, so that your agent still has room for your game.
- No promise that a game becomes good. Numbers show where you are; taste decides where to go.
