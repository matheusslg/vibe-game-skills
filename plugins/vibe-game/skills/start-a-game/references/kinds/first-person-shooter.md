# First-person shooter

Lives on: Seeing, aiming and moving feel like one action, and each short fight poses a new question.

Trust: **S** = published in the developer's own code, talk, paper or guideline, or quoted from the developer. **P** = press, report or fan wiki. **G** = our guess, no source. **-** = nothing solid found, so no number is given. "Computed" means worked out here from the published values. Pages read in December 2026. These numbers are places to start, not targets to defend.

| What | Number to start from | How to measure it in a running build | Source | Trust |
|---|---|---|---|---|
| Field of view | 90 degrees (Quake III, Doom 3); Team Fortress 2 starts at 75 with a player setting that defaults to 90 | Place two markers at the screen edges and compute the angle | [Quake III, cg_main.c](https://github.com/id-Software/Quake-III-Arena/blob/master/code/cgame/cg_main.c), [Doom 3, SysCvar.cpp](https://github.com/id-Software/DOOM-3/blob/master/neo/game/gamesys/SysCvar.cpp), [Team Fortress 2, clientmode_tf.cpp](https://github.com/ValveSoftware/source-sdk-2013/blob/master/src/game/client/tf/clientmode_tf.cpp) | S |
| Field of view slider | Reach at least 110 degrees, the top value quoted for Minecraft | Set the maximum and repeat the marker test | [Xbox Accessibility Guideline 117](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117) | S |
| Run speed | Quake III 320 units/s, 5.7 body heights/s; Half-Life 2 normal 190 and sprint 320 units/s, 2.6 and 4.4 body heights/s (body heights computed) | Time a run over a known length, divide by character height | [Quake III, g_main.c](https://github.com/id-Software/Quake-III-Arena/blob/master/code/game/g_main.c), [Half-Life 2, hl2_player.cpp](https://github.com/ValveSoftware/source-sdk-2013/blob/master/src/game/server/hl2/hl2_player.cpp), [Source SDK, gamerules.cpp](https://github.com/ValveSoftware/source-sdk-2013/blob/master/src/game/shared/gamerules.cpp) | S |
| Walk speed in metres | 4 m/s, crouched 1.35 m/s (Luanti, 1 node = 1 m) | Same run in metres | [Luanti, defaultsettings.cpp](https://github.com/luanti-org/luanti/blob/master/src/defaultsettings.cpp) | S |
| Stopping distance from full run | 45 units, 0.8 body heights, in 0.36 s (computed from Quake III friction 6 and stop speed 100) | Release the stick at full speed, log distance and time | [Quake III, bg_pmove.c](https://github.com/id-Software/Quake-III-Arena/blob/master/code/game/bg_pmove.c), [Quake III, g_main.c](https://github.com/id-Software/Quake-III-Arena/blob/master/code/game/g_main.c) | S |
| Jump height | Half-Life 2: 21 units, 0.29 body heights. Quake III: 45.6 units, 0.81 body heights, 0.34 s to top (all but the 21 units computed) | Log the highest point of the feet | [Source SDK, gamemovement.h](https://github.com/ValveSoftware/source-sdk-2013/blob/master/src/game/shared/gamemovement.h), [Quake III, bg_local.h](https://github.com/id-Software/Quake-III-Arena/blob/master/code/game/bg_local.h) | S |
| Eye height | 64 of 72 units (Half-Life 2) | Read the camera height above the floor | [Source SDK, gamerules.cpp](https://github.com/ValveSoftware/source-sdk-2013/blob/master/src/game/shared/gamerules.cpp) | S |
| Time to kill, automatic weapon | 1.4 s: 15 hits of 7 damage every 100 ms against 100 health, no misses (computed, Quake III). A fresh spawn has 125 health: 1.7 s | Fire at a still dummy, log first to last hit | [Quake III, g_weapon.c](https://github.com/id-Software/Quake-III-Arena/blob/master/code/game/g_weapon.c), [Quake III, g_client.c](https://github.com/id-Software/Quake-III-Arena/blob/master/code/game/g_client.c) | S |
| Time between shots | Machine gun 100 ms, rocket 800 ms, shotgun 1000 ms, rail gun 1500 ms | Log shot times while holding fire | [Quake III, g_weapon.c](https://github.com/id-Software/Quake-III-Arena/blob/master/code/game/g_weapon.c) | S |
| Zoom | 150 ms to change, from 90 to 22.5 degrees | Frames from press to final angle | [Quake III, cg_local.h](https://github.com/id-Software/Quake-III-Arena/blob/master/code/cgame/cg_local.h), [Quake III, cg_main.c](https://github.com/id-Software/Quake-III-Arena/blob/master/code/cgame/cg_main.c) | S |
| Return after death | 10 s waves (Source team modes); 1 s of spawn protection (Xonotic) | Timer from death to control; test damage during protection | [Source SDK, teamplayroundbased_gamerules.cpp](https://github.com/ValveSoftware/source-sdk-2013/blob/master/src/game/shared/teamplayroundbased_gamerules.cpp), [Xonotic, xonotic-server.cfg](https://github.com/xonotic/xonotic-data.pk3dir/blob/master/xonotic-server.cfg) | S |
| Rhythm | A 3-second loop inside a 30-second loop inside a 3-minute loop that is always different | Mark each decision, fight and goal on a recording and time the gaps | [Halo designer interview, Engadget](https://www.engadget.com/2011-07-14-half-minute-halo-an-interview-with-jaime-griesemer.html) | S |
| Delay between hand and screen | Under 100 ms for first person; a later paper argues for 60 or even 45 ms | High-speed camera on the mouse and the screen | [Claypool, latency and player actions, paper](https://ftp.cs.wpi.edu/pub/techreports/pdf/06-13.pdf), [Raaen and Gronli, latency thresholds, paper](https://ntnu.no/ojs/index.php/nikt/article/download/5252/4728/20457) | S |
| Recoil and bullet spread | no source found | Fire a full magazine at a wall from 10 m and measure the pattern | no source found | - |

## First grey-box test that proves the fun

Build one grey room with cover, one gun that needs 1.4 s of steady hits, and three simple enemies, then play fights of about 30 s at a 90-degree view. It passes when five fights in a row, with only the enemy positions changed, make a tester use at least three different routes or orders of attack.

The pass marks in this test are our proposals (trust G); the build values come from the table unless marked.

## Three most common mistakes

1. Quoting 30 seconds of fun repeated for ever. The designer says the quote is incomplete: the 30 seconds must sit in a 3-minute situation that always changes. Source: [Halo designer interview, Engadget](https://www.engadget.com/2011-07-14-half-minute-halo-an-interview-with-jaime-griesemer.html)
2. Shipping one fixed field of view and forced camera shake. The Xbox guideline asks for an adjustable view and a way to turn these effects down. Source: [Xbox Accessibility Guideline 117](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117)
3. Treating 10 ms of network delay as nothing. In Riot's tests a 10 ms change moved a 90% win rate from one player to the other. Source: [Riot, peeking into Valorant's netcode](https://technology.riotgames.com/news/peeking-valorants-netcode)

Which mistakes are the *most common* is our judgement; the sources show that each one happened, not how often.
