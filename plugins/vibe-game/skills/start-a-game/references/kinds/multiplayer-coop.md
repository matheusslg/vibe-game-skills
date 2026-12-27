# Multiplayer co-op

Lives on: Friends share one situation, and the network never makes a teammate look like a liar.

Trust: **S** = published in the developer's own code, talk, paper or guideline, or quoted from the developer. **P** = press, report or fan wiki. **G** = our guess, no source. **-** = nothing solid found, so no number is given. "Computed" means worked out here from the published values. Pages read in December 2026. These numbers are places to start, not targets to defend.

| What | Number to start from | How to measure it in a running build | Source | Trust |
|---|---|---|---|---|
| Server updates of the game world | 20 a second (Quake III), 66.7 (Source engine default, computed from 0.015 s), 128 (Valorant) | Count server steps per second under full load | [Quake III, sv_init.c](https://github.com/id-Software/Quake-III-Arena/blob/master/code/server/sv_init.c), [Source SDK, const.h](https://github.com/ValveSoftware/source-sdk-2013/blob/master/src/public/const.h), [Riot, Valorant's 128-tick servers](https://technology.riotgames.com/news/valorants-128-tick-servers) | S |
| Updates sent to each player | 21 a second, later 63 (Overwatch on PC) | Count packets per second at the client | [Game Informer on Overwatch update rate](https://gameinformer.com/b/news/archive/2016/08/12/overwatch-is-getting-high-bandwidth-63hz-tick-rate-for-all-modes) | P |
| Server time per step | 7.8125 ms at 128 steps; Riot allowed 2.34 ms per game to fit several on one core | Longest step in a full match | [Riot, Valorant's 128-tick servers](https://technology.riotgames.com/news/valorants-128-tick-servers) | S |
| Delay used to smooth other players | 100 ms (Source engine default); 150 ms at 30 packets a second, 85 ms at 60 | Compare a moving teammate on two screens side by side | [Source SDK, cdll_bounded_cvars.cpp](https://github.com/ValveSoftware/source-sdk-2013/blob/master/src/game/client/cdll_bounded_cvars.cpp), [Glenn Fiedler, snapshot interpolation](https://gafferongames.com/post/snapshot_interpolation/) | S |
| Rule behind it | Three times the gap between packets, to survive two lost in a row | Drop two packets in a row, look for a jump | [Glenn Fiedler, snapshot interpolation](https://gafferongames.com/post/snapshot_interpolation/) | S |
| Bandwidth per player | 256 kbit/s as a design target | Bytes per second per client in the busiest fight | [Glenn Fiedler, snapshot compression](https://gafferongames.com/post/snapshot_compression/) | S |
| Bandwidth of a shipped 16-player match | 250 kbit/s, against 384 before the work (Halo: Reach) | Same | [Edgegap on Halo: Reach netcode](https://edgegap.com/blog/game-backend-deep-dive-halo-reach-netcode-host-migration) | P |
| Voice | 16 to 20 kbit/s for clear speech (Opus) | Bytes per second while one person talks | [Opus for RTP, RFC 7587](https://www.rfc-editor.org/rfc/rfc7587.txt) | S |
| Delay players accept | 100 ms first person, 500 ms third person, 1000 ms seen from above | Add delay in steps and score the same task | [Claypool, latency and player actions, paper](https://ftp.cs.wpi.edu/pub/techreports/pdf/06-13.pdf) | S |
| Rewind to judge a hit | 1.0 s at most (Source engine) | Shoot a moving target with added delay | [Source SDK, player_lagcompensation.cpp](https://github.com/ValveSoftware/source-sdk-2013/blob/master/src/game/server/player_lagcompensation.cpp) | S |
| Fixed delay on attacks to hide the network | 33 ms (For Honor) | Frames from press to motion | [For Honor, input delay](https://www.ubisoft.com/en-ca/game/for-honor/news-updates/4qgcoZf3m61lpWD8GlN4JO/input-delay-in-for-honor) | S |
| Group and pressure | 4 players, 20 to 30 enemies every 90 to 180 s, 30 to 45 s of calm (Left 4 Dead) | Log waves, damage and who was alone | [Left 4 Dead AI systems, Valve slides](https://cdn.cloudflare.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf) | S |
| Enemy health per extra player, time to rejoin | no source found | Log win rate by group size and seconds from drop to control | no source found | - |

## First grey-box test that proves the fun

Join two computers through a simulated line with 100 ms delay and 2% loss (the loss value is our guess), 30 packets a second and 150 ms of smoothing, and give both players one box that only two can lift. It passes when they carry it over 50 m ten times without an argument about where it is, below 256 kbit/s each.

The pass marks in this test are our proposals (trust G); the build values come from the table unless marked.

## Three most common mistakes

1. Smoothing with too little buffer. With less than three packet gaps, two lost packets in a row show as a jump. Source: [Glenn Fiedler, snapshot interpolation](https://gafferongames.com/post/snapshot_interpolation/)
2. Testing on one local network. For Honor's team found that the first 100 ms of an attack was regularly skipped once a real network was in between. Source: [For Honor, fight system debrief](https://www.ubisoft.com/en-us/game/for-honor/news-updates/3zofBwXiVX8PXzYZv6PBAA/testing-grounds-fight-system-improvements-debrief)
3. Squeezing data before cutting it by design. In the reported Halo: Reach work, four of the five large savings were design changes. Source: [Edgegap on Halo: Reach netcode](https://edgegap.com/blog/game-backend-deep-dive-halo-reach-netcode-host-migration)

Which mistakes are the *most common* is our judgement; the sources show that each one happened, not how often.
