# Role-playing, turn based and action

Lives on: Choices made minutes ago decide the fight now, and the player can see that link.

Trust: **S** = published in the developer's own code, talk, paper or guideline, or quoted from the developer. **P** = press, report or fan wiki. **G** = our guess, no source. **-** = nothing solid found, so no number is given. "Computed" means worked out here from the published values. Pages read in December 2026. These numbers are places to start, not targets to defend.

| What | Number to start from | How to measure it in a running build | Source | Trust |
|---|---|---|---|---|
| Chance to be hit, by ground | 60% on flat ground, 50% in forest and hills, 40% in villages, castles and mountains (Wesnoth, common foot soldier) | Log 1,000 attacks per ground type | [Battle for Wesnoth, units.cfg](https://github.com/wesnoth/wesnoth/blob/master/data/core/units.cfg) | S |
| Hits to defeat an equal | 6 hits: 36 health against 7 damage, 3 blows per turn (computed) | Count hits and turns in 100 automatic fights | [Battle for Wesnoth, Loyalist_Spearman.cfg](https://github.com/wesnoth/wesnoth/blob/master/data/core/units/humans/Loyalist_Spearman.cfg) | S |
| Kills to the first level-up | 6 kills of level-1 enemies: 42 points needed, 8 per kill (computed; other fights give 1 each) | Log fights and minutes to each level | [Battle for Wesnoth, Loyalist_Spearman.cfg](https://github.com/wesnoth/wesnoth/blob/master/data/core/units/humans/Loyalist_Spearman.cfg), [Battle for Wesnoth, game_config.cpp](https://github.com/wesnoth/wesnoth/blob/master/src/game_config.cpp) | S |
| Growth of points per level | 300, 900, 2,700, 6,500, 14,000 in total for levels 2 to 6 (D&D) | Plot minutes per level in a full run | [D&D Basic Rules 2014, characters](https://www.dndbeyond.com/sources/dnd/basic-rules-2014/step-by-step-characters) | S |
| Fights between full rests | 6 to 8 medium or hard ones, with short rests after one third and two thirds | Log health and spells left at each fight's start | [D&D Basic Rules 2014, combat encounters](https://www.dndbeyond.com/sources/dnd/basic-rules-2014/building-combat-encounters) | S |
| Extra weight for groups | Multiply total enemy value by 1.5 for two enemies, by 2 for three to six | Compare health lost against one strong and several weak enemies | [D&D Basic Rules 2014, combat encounters](https://www.dndbeyond.com/sources/dnd/basic-rules-2014/building-combat-encounters) | S |
| Shown odds against felt odds | At 3 to 1 and 4 to 1 players expect to win; at 2 to 1 they accept some losses, but not several in a row | Log losses at each shown chance and what the tester says | [Shacknews report on Sid Meier's talk](https://www.shacknews.com/article/62807/sid-meier-and-rob-pardo) | P |
| First strong reward | Inside the first 15 minutes | Stopwatch from new game to first reward | [Game Developer report on Sid Meier's talk](https://www.gamedeveloper.com/game-platforms/gdc-sid-meier-s-lessons-on-gamer-psychology) | P |
| Rhythm of basic skills in action combat | 2.5 s between skills (Final Fantasy XIV) | Log times between skill uses | [Final Fantasy XIV, official job guide](https://na.finalfantasyxiv.com/jobguide/paladin/) | S |
| Delay between hand and screen | Under 500 ms for third-person role-playing over a network | Add delay in steps and score the same fight | [Claypool, latency and player actions, paper](https://ftp.cs.wpi.edu/pub/techreports/pdf/06-13.pdf) | S |
| Silent reading speed | 238 words a minute, 260 for fiction; 183 read aloud | Words on screen divided by time before the tester continues | [Brysbaert 2019, reading rate review, paper](https://gwern.net/doc/psychology/linguistics/2019-brysbaert.pdf) | S |
| Minutes between level-ups, length of a quest | no source found | Log both in every full run | no source found | - |

## First grey-box test that proves the fun

Build three fights in a row on a plain grid with 36 health, 7 damage and a visible hit chance of 40, 50 or 60% by ground, and let health carry over from fight to fight. It passes when testers who lose name one earlier choice they would change, and when at least two different plans each win 4 of 10 tries.

The pass marks in this test are our proposals (trust G); the build values come from the table unless marked.

## Three most common mistakes

1. Showing honest odds and expecting them to feel fair. Testers expected to win every 3-to-1 fight although 25% are lost, so Civilization Revolution changed the real maths. Source: [Shacknews report on Sid Meier's talk](https://www.shacknews.com/article/62807/sid-meier-and-rob-pardo)
2. Balancing each fight alone. The D&D rules also set a budget for the whole day, 6 to 8 fights with two short rests. Source: [D&D Basic Rules 2014, combat encounters](https://www.dndbeyond.com/sources/dnd/basic-rules-2014/building-combat-encounters)
3. Adding up enemy strength in a straight line. More enemies mean more attacks per round, so the same total is worth more in a group. Source: [D&D Basic Rules 2014, combat encounters](https://www.dndbeyond.com/sources/dnd/basic-rules-2014/building-combat-encounters)

Which mistakes are the *most common* is our judgement; the sources show that each one happened, not how often.
