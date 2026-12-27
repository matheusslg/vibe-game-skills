# Open world

Lives on: The player sees something in the distance, goes there because they chose to, and is rewarded on the way.

Trust: **S** = published in the developer's own code, talk, paper or guideline, or quoted from the developer. **P** = press, report or fan wiki. **G** = our guess, no source. **-** = nothing solid found, so no number is given. "Computed" means worked out here from the published values. Pages read in December 2026. These numbers are places to start, not targets to defend.

| What | Number to start from | How to measure it in a running build | Source | Trust |
|---|---|---|---|---|
| Time between things worth looking at | 40 s (reported: a Witcher 3 developer said it in a video interview, which we have not seen ourselves) | Walk ten random straight lines, log seconds between sights | [Tech4Gamers on the Witcher 3 world](https://tech4gamers.com/why-the-witcher-3s-open-world-remains-the-gold-standard/) | P |
| Metres that gives on foot | 160 m at a 4 m/s walk (computed from the row above and Luanti's speed) | Same walk in metres | [Tech4Gamers on the Witcher 3 world](https://tech4gamers.com/why-the-witcher-3s-open-world-remains-the-gold-standard/), [Luanti, defaultsettings.cpp](https://github.com/luanti-org/luanti/blob/master/src/defaultsettings.cpp) | P |
| Walk speed | 4 m/s (Luanti) | Time 100 m | [Luanti, defaultsettings.cpp](https://github.com/luanti-org/luanti/blob/master/src/defaultsettings.cpp) | S |
| Walk and sprint in Minecraft | 4.317 and 5.612 m/s | Time 100 m | [Minecraft Wiki, Sprinting](https://minecraft.wiki/w/Sprinting) | P |
| Length of a day | 20 minutes (Luanti, time speed 72) | Stopwatch from noon to noon | [Luanti, defaultsettings.cpp](https://github.com/luanti-org/luanti/blob/master/src/defaultsettings.cpp) | S |
| Longer day | 72 minutes in Skyrim (computed from its 20-to-1 clock) | Same | [UESP, Skyrim: Time (fan wiki)](https://en.uesp.net/wiki/Skyrim:Time) | P |
| World tile | 128 m square, about 800 of them, one new tile about every second at top speed (Marvel's Spider-Man) | Log tile loads per second on the fastest route | [PlayStation Blog, Insomniac interview](https://blog.playstation.com/2018/09/06/insomniac-interview-the-tech-behind-marvels-spider-man) | S |
| Streaming start values in Unreal | 128 m cells, loaded within 256 m | Log the distance at which a cell appears | [Unreal Engine, World Partition](https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-in-unreal-engine) | S |
| Data per tile | About 2 MB compressed for a 200 m tile (Ghost of Tsushima; the article's wording of the size is unclear) | File size of each tile | [Automaton on Ghost of Tsushima (Japanese)](https://automaton-media.com/articles/newsjp/20200718-130952/) | P |
| Frame rate floor on a handheld | 30 fps at 1280 x 800 (Steam Deck) | Worst 1% of frames on the fastest route | [Steam Deck compatibility rules](https://partner.steamgames.com/doc/steamdeck/compat) | S |
| World size, share of the map that players see, fast travel wait | no source found | Log a heat map of positions and every loading time | no source found | - |
| Share of the way on which the goal or its landmark is in the picture | no source found | Robot walks the way and logs it, see the runs in `robot-playtest` | no source found | - |

## First grey-box test that proves the fun

Build a 500 m square of plain ground with hills, 128 m tiles, a 4 m/s walk and one simple landmark or event every 160 m. It passes when 4 of 5 testers without a goal or map leave the straight path within 2 minutes, and the fastest route shows no missing tile and no frame above 33.3 ms.

The pass marks in this test are our proposals (trust G); the build values come from the table unless marked.

## Three most common mistakes

1. Choosing the top speed after the loading system. Spider-Man's team had to load a new 128 m tile about every second at full speed; speed and tile size are one decision. Source: [PlayStation Blog, Insomniac interview](https://blog.playstation.com/2018/09/06/insomniac-interview-the-tech-behind-marvels-spider-man)
2. Making the world large before it is interesting. The reported Witcher 3 rule sets the time between sights first, and distance follows from speed. Source: [Tech4Gamers on the Witcher 3 world](https://tech4gamers.com/why-the-witcher-3s-open-world-remains-the-gold-standard/)
3. Checking the frame rate while standing still. Measure on the fastest route, where streaming works hardest (our advice, no source). Source: none, our advice (G)

Which mistakes are the *most common* is our judgement; the sources show that each one happened, not how often.
