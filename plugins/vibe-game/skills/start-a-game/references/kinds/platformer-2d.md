# 2D platformer

Lives on: A jump the player trusts: the character does what the thumb meant, and a failed try costs seconds.

Trust: **S** = published in the developer's own code, talk, paper or guideline, or quoted from the developer. **P** = press, report or fan wiki. **G** = our guess, no source. **-** = nothing solid found, so no number is given. "Computed" means worked out here from the published values. Pages read in December 2026. These numbers are places to start, not targets to defend.

| What | Number to start from | How to measure it in a running build | Source | Trust |
|---|---|---|---|---|
| Coyote time (jump still works after leaving a ledge) | 100 ms in Celeste (`JumpGraceTime` 0.1 s). VVVVVV allows 2 ticks of 34 ms = 68 ms (computed) | Script: walk off a ledge, press jump N frames later, log the last N that still jumps | [Celeste, Player.cs](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs), [VVVVVV, Entity.cpp](https://github.com/TerryCavanagh/VVVVVV/blob/master/desktop_version/src/Entity.cpp), [VVVVVV, Game.cpp](https://github.com/TerryCavanagh/VVVVVV/blob/master/desktop_version/src/Game.cpp) | S |
| Jump buffer (press just before landing still counts) | 170 ms in VVVVVV: 5 ticks of 34 ms (computed; its button flips gravity instead of jumping) | Script: press N frames before landing, log the largest N that still jumps | [VVVVVV, Input.cpp](https://github.com/TerryCavanagh/VVVVVV/blob/master/desktop_version/src/Input.cpp), [VVVVVV, Game.cpp](https://github.com/TerryCavanagh/VVVVVV/blob/master/desktop_version/src/Game.cpp) | S |
| Full jump: height and time to top | 28.5 px, which is 3.6 tiles of 8 px, in 0.35 s (computed by simulating Celeste's constants at 60 fps with jump held; not measured in the game) | Log the highest point and its time after the press | [Celeste, Player.cs](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs) | S |
| Shortest hop from a tap | 7 px in 0.12 s (computed the same way, button held for one frame) | Same log with a one-frame press | [Celeste, Player.cs](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs) | S |
| Window in which holding makes the jump higher | 0.2 s (`VarJumpTime`) | Release after N frames, plot height against N; the curve must go flat here | [Celeste, Player.cs](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs) | S |
| Hang at the top | Half gravity while vertical speed is under 40 px/s and jump is held; normal gravity 900 px/s2 | Log vertical speed per frame around the top | [Celeste, Player.cs](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs) | S |
| Run speed and time to reach it | 90 px/s, or 11.25 tiles/s; 0.09 s to full speed at 1000 px/s2 (both conversions computed) | Frames from first input to 100% speed | [Celeste, Player.cs](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs) | S |
| Control in the air | 0.65 of ground acceleration (`AirMult`) | Time to full speed in the air divided by time on the ground | [Celeste, Player.cs](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs) | S |
| Fastest fall | 160 px/s; 240 px/s when holding down | Log speed on a long drop | [Celeste, Player.cs](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs) | S |
| Corner forgiveness when the head clips a block | 4 px sideways, half a tile | Jump under a block edge at 1 px steps, log where the character still slips past | [Celeste, Player.cs](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs) | S |
| Wall jump reach | 3 px in the code (`WallJumpCheckDist`); the developer's article says 2 px | Press jump at 1 px steps away from a wall | [Celeste, Player.cs](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs), [Celeste and forgiveness, by its developer](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html) | S |
| Dash | 240 px/s for 0.15 s, after a 0.05 s freeze | Log speed and paused frames after the press | [Celeste, Player.cs](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs) | S |
| Time from death to control | No number published; Super Meat Boy's developer calls it almost instantaneous | Timer from the death event to the first accepted input | [Super Meat Boy developer on difficulty](https://www.gamedeveloper.com/game-platforms/-i-super-meat-boy-i-s-mcmillen-explains-why-so-hard-) | - |
| Checkpoint distance in seconds | no source found | Time a clean run between checkpoints and log it per level | no source found | - |

## First grey-box test that proves the fun

Build one flat screen of plain boxes with five gaps, using a 0.35 s rise, 100 ms coyote time and a 170 ms buffer; a full jump at run speed then carries about 61 px, or 7.7 tiles (computed), so make the widest gap 7 tiles. It passes when a new player chooses to retry after ten deaths and the log shows zero deaths where jump was pressed within 100 ms after the ledge or 170 ms before landing.

The pass marks in this test are our proposals (trust G); the build values come from the table unless marked.

## Three most common mistakes

1. Judging the jump by the exact pixel, so the player feels cheated. Celeste's developer lists ten separate tricks that bend the rules in the player's favour. Source: [Celeste and forgiveness, by its developer](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html)
2. Making failure expensive. The Super Meat Boy developer counts the penalty as restart time plus the length of the level, and keeps both small. Source: [Super Meat Boy developer on difficulty](https://www.gamedeveloper.com/game-platforms/-i-super-meat-boy-i-s-mcmillen-explains-why-so-hard-)
3. Copying a frame count without its tick length. VVVVVV's 5 ticks last 170 ms because its tick is 34 ms; 5 frames at 60 fps last only 83 ms (computed). Store these values in milliseconds. Source: [VVVVVV, Input.cpp](https://github.com/TerryCavanagh/VVVVVV/blob/master/desktop_version/src/Input.cpp), [VVVVVV, Game.cpp](https://github.com/TerryCavanagh/VVVVVV/blob/master/desktop_version/src/Game.cpp)

Which mistakes are the *most common* is our judgement; the sources show that each one happened, not how often.
