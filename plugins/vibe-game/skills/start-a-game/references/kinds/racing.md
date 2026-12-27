# Arcade racing and driving

Lives on: Speed the player can feel and steer, where a better line always beats a lucky one.

Trust: **S** = published in the developer's own code, talk, paper or guideline, or quoted from the developer. **P** = press, report or fan wiki. **G** = our guess, no source. **-** = nothing solid found, so no number is given. "Computed" means worked out here from the published values. Pages read in December 2026. These numbers are places to start, not targets to defend.

| What | Number to start from | How to measure it in a running build | Source | Trust |
|---|---|---|---|---|
| Top speed | 25 m/s for a kart, before class and difficulty factors | Log the speed at the end of a long straight | [SuperTuxKart, kart_characteristics.xml](https://github.com/supertuxkart/stk-code/blob/master/data/kart_characteristics.xml) | S |
| Turning circle grows with speed | Radius 2 m standing, 7.5 m at 10 m/s, 15 m at 25 m/s, 30 m at 45 m/s | Full lock at fixed speeds, fit a circle to the path | [SuperTuxKart, kart_characteristics.xml](https://github.com/supertuxkart/stk-code/blob/master/data/kart_characteristics.xml) | S |
| Turn rate that gives | 76 degrees/s at 10 m/s, 95 degrees/s at 25 m/s (computed) | Heading change over 1 s at full lock | [SuperTuxKart, kart_characteristics.xml](https://github.com/supertuxkart/stk-code/blob/master/data/kart_characteristics.xml) | S |
| Steering response | About 0.2 s to full lock, 0.1 s back to centre | Log the wheel angle after a key press and a release | [SuperTuxKart, kart_characteristics.xml](https://github.com/supertuxkart/stk-code/blob/master/data/kart_characteristics.xml) | S |
| Drift reward | 1.0 s of drift gives +4.5 m/s for 3.0 s; 3.0 s gives +6.5 m/s for 4.0 s | Log speed gain against drift time | [SuperTuxKart, kart_characteristics.xml](https://github.com/supertuxkart/stk-code/blob/master/data/kart_characteristics.xml) | S |
| Slipstream | Zone 8 m long and 4 m wide at 20 m/s; 2.5 s inside earns +3 m/s | Follow a car at fixed gaps, log when the boost starts | [SuperTuxKart, kart_characteristics.xml](https://github.com/supertuxkart/stk-code/blob/master/data/kart_characteristics.xml) | S |
| Field of view | 80 degrees for one player; 65, 50, 75 for two, three, four on one screen. The camera also moves back as speed rises | Marker test at rest and at top speed | [SuperTuxKart, stk_config.xml](https://github.com/supertuxkart/stk-code/blob/master/data/stk_config.xml), [SuperTuxKart, camera_normal.cpp](https://github.com/supertuxkart/stk-code/blob/master/src/graphics/camera/camera_normal.cpp) | S |
| Cost of a crash | Rescue 1.2 s; explosion 1.5 s, then 7 s without being hit again | Time lost against a clean ghost run | [SuperTuxKart, kart_characteristics.xml](https://github.com/supertuxkart/stk-code/blob/master/data/kart_characteristics.xml) | S |
| Start | Ready and set last 1 s each; leaving early costs 1 s | Log lights and first accepted throttle | [SuperTuxKart, world_status.cpp](https://github.com/supertuxkart/stk-code/blob/master/src/modes/world_status.cpp), [SuperTuxKart, stk_config.xml](https://github.com/supertuxkart/stk-code/blob/master/data/stk_config.xml) | S |
| Race length | 4 laps by default (SuperTuxKart); at most 20 s for a short Trackmania map | Time of a clean run by the builder | [SuperTuxKart, user_config.hpp](https://github.com/supertuxkart/stk-code/blob/master/src/config/user_config.hpp), [Trackmania, Weekly Shorts rules](https://doc.trackmania.com/create/map-review/weekly-shorts-guidelines/) | S |
| Medal times | Gold 1.06, silver 1.2, bronze 1.5 times the author's time, rounded up | Compare with the spread of ten testers | [Trackmania community wiki, map editor](https://wiki.trackmania.io/en/content-creation/map-editor) | P |
| Real braking, for a car that should feel heavy | 23 m from 30 mph, 96 m from 70 mph, thinking distance included | Full brake from fixed speeds, log metres | [UK Highway Code, typical stopping distances](https://assets.publishing.service.gov.uk/media/559afb11ed915d1595000017/the-highway-code-typical-stopping-distances.pdf) | S |
| Input delay | Results get steeply worse above 50 ms and again above 150 ms | High-speed camera on hand and screen | [Claypool, latency and player actions, paper](https://ftp.cs.wpi.edu/pub/techreports/pdf/06-13.pdf) | S |
| Strength of helping the last car (rubber band) | no source found | Log the speed bonus against the gap to the leader | no source found | - |

## First grey-box test that proves the fun

Build one flat loop with one hairpin and one fast bend that takes about 20 s, with a 25 m/s car, 0.2 s steering and a turning circle that grows with speed. It passes when a new player's best time still falls after 10 laps and they ask for one more try, with no scenery and no opponents.

The pass marks in this test are our proposals (trust G); the build values come from the table unless marked.

## Three most common mistakes

1. One turn rate for every speed. Linking the Warthog's turn rate to its speed made it easier to control and feel faster. Source: [Halo designer interview, Engadget](https://www.engadget.com/2011-07-14-half-minute-halo-an-interview-with-jaime-griesemer.html)
2. Making the first track too long. Trackmania's team lowered its short-map limit to 20 s after calling longer ones a little much. Source: [Trackmania news](https://www.trackmania.com/news/8560?lang=en), [Trackmania, Weekly Shorts rules](https://doc.trackmania.com/create/map-review/weekly-shorts-guidelines/)
3. Leaving input delay for later. In the driving study performance already drops steeply above 50 ms, before most players would name delay as the cause (the second half is our reading, not the paper's). Source: [Claypool, latency and player actions, paper](https://ftp.cs.wpi.edu/pub/techreports/pdf/06-13.pdf)

Which mistakes are the *most common* is our judgement; the sources show that each one happened, not how often.
