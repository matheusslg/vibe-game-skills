# Mobile casual, one touch

Lives on: One thumb, one rule, and a reason to try again before the bus arrives.

Trust: **S** = published in the developer's own code, talk, paper or guideline, or quoted from the developer. **P** = press, report or fan wiki. **G** = our guess, no source. **-** = nothing solid found, so no number is given. "Computed" means worked out here from the published values. Pages read in December 2026. These numbers are places to start, not targets to defend.

| What | Number to start from | How to measure it in a running build | Source | Trust |
|---|---|---|---|---|
| Touch target | 48 x 48 dp, about 9 mm, 8 dp apart (Android); 44 x 44 pt (Apple) | Overlay all touch areas on a screenshot, script the smallest | [Android, touch target size](https://support.google.com/accessibility/android/answer/7101858), [Apple, designing for games](https://developer.apple.com/design/human-interface-guidelines/designing-for-games) | S |
| First frame after tapping the icon | 400 ms (Apple) | Slow-motion video of a cold start | [Apple, WWDC 2019 session 423](https://developer.apple.com/videos/play/wwdc2019/423/) | S |
| Frame budget | About 22 ms at 30 fps, leaving 35% idle against heat | Frame time log after 10 minutes of play | [Unity, profiling best practices](https://unity.com/how-to/best-practices-for-profiling-game-performance) | S |
| Slow session limit | More than 25% of frames slower than 50 ms (or 34 ms for the 30 fps measure) | Share of slow frames per session | [Android, slow sessions](https://developer.android.com/topic/performance/vitals/slow-session) | S |
| Crash and freeze limits in the store | 1.09% of daily users see a crash, 0.47% a freeze; 8% on one phone model | Store console, per model | [Android vitals for games](https://developer.android.com/games/optimize/vitals) | S |
| Text | 17 pt by default, 11 pt at least (Apple) | Script over all labels | [Apple, designing for games](https://developer.apple.com/design/human-interface-guidelines/designing-for-games) | S |
| Words on screen at once | 8 at most | Count per tutorial screen | [Plants vs. Zombies designer, tutorial tips](https://www.gamedeveloper.com/design/gdc-2012-10-tutorial-tips-from-i-plants-vs-zombies-i-creator-george-fan) | S |
| One session | 3.1 to 3.5 minutes in the middle, just over 8 minutes for the top 10% of games | Log start and stop | [GameAnalytics 2026 benchmarks](https://investgame.net/wp-content/uploads/2026/01/2026-01-27-2026-mobile-pc-benchmarks_compressed.pdf) | P |
| Sessions a day | 3.8 to 3.9 in the middle, 5.3 to 5.7 for the top 25% | Log starts per player and day | [GameAnalytics 2026 benchmarks](https://investgame.net/wp-content/uploads/2026/01/2026-01-27-2026-mobile-pc-benchmarks_compressed.pdf) | P |
| Players back after 1 day | About 22% in the middle, just above 30% for the top 25% | Return rate by install day | [GameAnalytics 2026 benchmarks](https://investgame.net/wp-content/uploads/2026/01/2026-01-27-2026-mobile-pc-benchmarks_compressed.pdf) | P |
| Players back after 7 and 30 days | Just under 4% and about 0.68 to 0.79% in the middle; 6 to 7% and 1.6 to 1.8% for the top 25% | Same | [GameAnalytics 2026 benchmarks](https://investgame.net/wp-content/uploads/2026/01/2026-01-27-2026-mobile-pc-benchmarks_compressed.pdf) | P |
| Time to feel the value | Inside the first 10 to 15 minutes, says a contributor to the report | Stopwatch to the first unprompted smile or retry | [GameAnalytics 2026 benchmarks](https://investgame.net/wp-content/uploads/2026/01/2026-01-27-2026-mobile-pc-benchmarks_compressed.pdf) | P |
| Seconds in one round, time between adverts | no source found | Log round length and tries per session | no source found | - |

## First grey-box test that proves the fun

Build one mechanic with one touch, no menu and no more than 8 words, with the first frame inside 400 ms and restart on the next tap. It passes when 4 of 5 people handed the phone without a word play for more than 3 minutes, the middle session length in the 2026 report.

The pass marks in this test are our proposals (trust G); the build values come from the table unless marked.

## Three most common mistakes

1. Teaching with text and pop-ups. The Plants vs. Zombies designer limits the screen to eight words and holds back even basic ideas. Source: [Plants vs. Zombies designer, tutorial tips](https://www.gamedeveloper.com/design/gdc-2012-10-tutorial-tips-from-i-plants-vs-zombies-i-creator-george-fan)
2. Filling the whole frame time. Unity advises leaving about 35% idle on phones, so 30 fps means 22 ms, not 33. Source: [Unity, profiling best practices](https://unity.com/how-to/best-practices-for-profiling-game-performance)
3. Putting the good part late. A contributor to the 2026 report says a player who does not feel the value in 10 to 15 minutes is gone. Source: [GameAnalytics 2026 benchmarks](https://investgame.net/wp-content/uploads/2026/01/2026-01-27-2026-mobile-pc-benchmarks_compressed.pdf)

Which mistakes are the *most common* is our judgement; the sources show that each one happened, not how often.
