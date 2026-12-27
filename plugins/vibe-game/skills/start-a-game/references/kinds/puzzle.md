# Puzzle

Lives on: The moment the player sees the answer alone; the game only has to make that moment clear and frequent.

Trust: **S** = published in the developer's own code, talk, paper or guideline, or quoted from the developer. **P** = press, report or fan wiki. **G** = our guess, no source. **-** = nothing solid found, so no number is given. "Computed" means worked out here from the published values. Pages read in December 2026. These numbers are places to start, not targets to defend.

| What | Number to start from | How to measure it in a running build | Source | Trust |
|---|---|---|---|---|
| Words on screen at once | 8 at most, broken only now and then (Plants vs. Zombies designer) | Count words on every tutorial screen | [Plants vs. Zombies designer, tutorial tips](https://www.gamedeveloper.com/design/gdc-2012-10-tutorial-tips-from-i-plants-vs-zombies-i-creator-george-fan) | S |
| Pace of new ideas | Money, a basic idea in Plants vs. Zombies, waits until 10 levels are done | List the first level of each new rule; look for two in one level | [Plants vs. Zombies designer, tutorial tips](https://www.gamedeveloper.com/design/gdc-2012-10-tutorial-tips-from-i-plants-vs-zombies-i-creator-george-fan) | P |
| Slide of a piece | 100 ms (2048) | Frames from input to rest | [2048, main.scss](https://github.com/gabrielecirulli/2048/blob/master/style/main.scss) | S |
| New piece or merge effect | 200 ms (2048) | Frames of the effect; input must work during it | [2048, main.scss](https://github.com/gabrielecirulli/2048/blob/master/style/main.scss) | S |
| End screen | Waits 1200 ms, then fades in over 800 ms (2048) | Timer from the last move to a readable message | [2048, main.scss](https://github.com/gabrielecirulli/2048/blob/master/style/main.scss) | S |
| Random pieces | 90% low tile, 10% high tile, 2 tiles at the start (2048) | Count 1,000 spawns | [2048, game_manager.js](https://github.com/gabrielecirulli/2048/blob/master/js/game_manager.js) | S |
| Falling block: field | 10 columns, 20 visible rows | Read from the build | [Tetris wiki, Tetris Guideline (fan wiki)](https://tetris.wiki/Tetris_Guideline) | P |
| Falling block: time to adjust after landing | 0.5 s | Timer from touch to lock | [Tetris wiki, Tetris Guideline (fan wiki)](https://tetris.wiki/Tetris_Guideline) | P |
| Falling block: held key | 167 ms before repeat, then a step every 33 ms | Log piece position while the key is held | [Tetris wiki, Tetris Guideline (fan wiki)](https://tetris.wiki/Tetris_Guideline) | P |
| Difficulty of a level | Measure it as wins divided by tries, as King does. Target value: no source found | Log every start and every win per level | [King, playtesting with deep learning, paper](https://gwern.net/doc/reinforcement-learning/imitation-learning/2018-gudmundsson.pdf) | - |
| Players who see colours differently | About 1 in 12 men | Play every level in a greyscale filter | [US National Eye Institute](https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/color-blindness) | S |
| Undo depth, hint timing, minutes per puzzle | no source found | Log time to first move, time to solve and undo count per level | no source found | - |

## First grey-box test that proves the fun

Build one rule on a grid with plain squares and five levels, with no more than 8 words on screen, a 100 ms slide and an instant restart. It passes when 4 of 5 new testers solve level 3 without help and at least 3 of them say aloud why the solution works.

The pass marks in this test are our proposals (trust G); the build values come from the table unless marked.

## Three most common mistakes

1. Explaining with text what a level could show. The Plants vs. Zombies designer sets a limit of eight words. Source: [Plants vs. Zombies designer, tutorial tips](https://www.gamedeveloper.com/design/gdc-2012-10-tutorial-tips-from-i-plants-vs-zombies-i-creator-george-fan)
2. Telling pieces apart by colour alone. The Xbox guideline says colour alone should never carry information. Source: [Xbox Accessibility Guideline 103](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/103)
3. Teaching several rules at once. Plants vs. Zombies held back even its money for 10 levels. Source: [Plants vs. Zombies designer, tutorial tips](https://www.gamedeveloper.com/design/gdc-2012-10-tutorial-tips-from-i-plants-vs-zombies-i-creator-george-fan)

Which mistakes are the *most common* is our judgement; the sources show that each one happened, not how often.
