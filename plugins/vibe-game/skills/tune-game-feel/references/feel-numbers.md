# Starting numbers for feel

For the first try, not for the last word. `source` = linked, the number of *that* game. `measured` = our own work; treat every number as coming from a single game: a starting point, not a law. `guess` = common practice without a source we could open. More rows for your kind of game: `start-a-game/references/kinds/`.

Store times in milliseconds, never in frames: 5 steps are 83 ms in one game and 170 ms in another.

## Response

| what | start with | from |
|---|---|---|
| button to screen | 50 ms at 60 pictures per second is the best case, stay below 75 ms, 200 ms is unbearable | [source](https://www.gamedeveloper.com/programming/programming-responsiveness), [paper for the 75](https://ntnu.no/ojs/index.php/nikt/article/download/5252/4728/20457) |
| standing to full run | 90 ms (precise 2D), 420 ms (heavy 3D figure; 670 felt sluggish) | [source](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs), measured |
| control in the air | 0.65 of the ground | [source](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs) |

## Jumping

| what | start with | from |
|---|---|---|
| late jump after leaving an edge | 70 to 100 ms | [source](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs), [source](https://github.com/TerryCavanagh/VVVVVV/blob/master/desktop_version/src/Entity.cpp) |
| early press before landing | 100 to 170 ms | [source](https://github.com/TerryCavanagh/VVVVVV/blob/master/desktop_version/src/Input.cpp) for the 170, guess for the 100 |
| time to the top | 350 ms for 3.6 tiles; half gravity around the top while the button is held | [source](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs) (calculated from its constants) |
| holding makes the jump higher | during the first 200 ms | same |
| head clips a corner | slides past up to half a tile | same |
| widest gap in a level | 85 to 90% of the longest jump, without counting the late-jump help | guess |

## Hits

| what | start with | from |
|---|---|---|
| light attack, button to damage | 67 ms | [source](https://www.streetfighter.com/6/character/ryu/frame) |
| warning before a plain attack that a player should react to | 500 ms; 400 ms was too fast and got changed | [source](https://www.ubisoft.com/en-us/game/for-honor/news-updates/3zofBwXiVX8PXzYZv6PBAA/testing-grounds-fight-system-improvements-debrief) |
| pause at the moment of a hit | 50 ms light, up to 200 ms heavy; grows with the damage | [fan wiki](https://www.ssbwiki.com/Hitlag) for the growth, guess for the rest |
| sound, flash and reaction of the target | in the same picture as the hit | guess |
| camera shake | under 300 ms, dies away, can be switched off | guess: nobody published a number |

## Being seen

| what | start with | from |
|---|---|---|
| time in view before an enemy notices | 1 to 2 s | [source](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf) |
| from being seen until enemies search, when the player has slipped away | about 30 s; at nearly 2 minutes they seemed not to react | same |

## Camera

| what | start with | from |
|---|---|---|
| behind a figure | 2.4 m, turning point 1.6 m high | [source](https://github.com/godotengine/tps-demo/blob/master/player/player.tscn) (an engine's demo) |
| behind and above the player | lower than everything that hangs above them; looking down 3 degrees worked, 11 did not | measured |
| sideways shift | shrinks together with the distance in narrow rooms | measured |

## Difficulty

| what | start with | from |
|---|---|---|
| section to repair | middle time over 1.5 times the plan | guess |
| difficulty as a number | wins divided by tries, for each level | [paper](https://gwern.net/doc/reinforcement-learning/imitation-learning/2018-gudmundsson.pdf) |
| rules without a screen | 300 simulated games by a sensible player; the win rate stays in the band you wrote down | measured |
