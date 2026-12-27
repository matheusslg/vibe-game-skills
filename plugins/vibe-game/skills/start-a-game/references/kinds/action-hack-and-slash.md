# Top-down or side action, hack and slash

Lives on: Every hit can be read before it lands, is felt when it lands, and leaves a clear moment to answer.

Trust: **S** = published in the developer's own code, talk, paper or guideline, or quoted from the developer. **P** = press, report or fan wiki. **G** = our guess, no source. **-** = nothing solid found, so no number is given. "Computed" means worked out here from the published values. Pages read in December 2026. These numbers are places to start, not targets to defend.

| What | Number to start from | How to measure it in a running build | Source | Trust |
|---|---|---|---|---|
| Light attack: button to first damaging frame | 4 frames, 67 ms at 60 fps (computed), Ryu's standing light punch | Frame-step a capture from the press to the hit | [Street Fighter 6, official frame data, Ryu](https://www.streetfighter.com/6/character/ryu/frame) | S |
| Medium and heavy attack start-up | 6 and 10 frames, 100 and 167 ms (computed), Ryu's standing punches | Same, per attack | [Street Fighter 6, official frame data, Ryu](https://www.streetfighter.com/6/character/ryu/frame) | S |
| Recovery after a light, medium, heavy punch | 7, 11, 18 frames | Frames from the last damaging frame to the first accepted input | [Street Fighter 6, official frame data, Ryu](https://www.streetfighter.com/6/character/ryu/frame) | S |
| Damage of light, medium, heavy | 300, 600, 800 | Damage log per hit; check that slower always pays more | [Street Fighter 6, official frame data, Ryu](https://www.streetfighter.com/6/character/ryu/frame) | S |
| Fastest plain attack a player should have to react to | 500 ms: Ubisoft slowed its neutral 400 ms attacks to this | Time from the first visible wind-up frame to damage | [For Honor, fight system debrief](https://www.ubisoft.com/en-us/game/for-honor/news-updates/3zofBwXiVX8PXzYZv6PBAA/testing-grounds-fight-system-improvements-debrief) | S |
| Gap that makes a success look different from a failure | At least 100 ms between a successful and a failed block | Capture both cases and compare the first frame that differs | [For Honor, input delay](https://www.ubisoft.com/en-ca/game/for-honor/news-updates/4qgcoZf3m61lpWD8GlN4JO/input-delay-in-for-honor) | S |
| Reward window after a parry | 600 ms after parrying a heavy attack, 900 ms after a light one | Log the slowest attack that still lands after a parry | [For Honor, core fight update](https://www.ubisoft.com/en-us/game/for-honor/news-updates/1ZO1qG5mqCaURiMFVgwlJl/season-5-core-fight-update) | S |
| Hit-stop, short | 0.05 s for a dash and 0.1 s for a launch by explosion in Celeste | Count frames in which both bodies stand still | [Celeste, Player.cs](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs) | S |
| Hit-stop that grows with damage | Smash Ultimate: damage x 0.65 + 6 frames, rounded down, cap 30 frames; a 10-damage hit gives 12 frames (computed) | Plot paused frames against damage | [SmashWiki, Hitlag (fan wiki)](https://www.ssbwiki.com/Hitlag) | P |
| Wave spacing | 2 minutes, first wave after twice that (Mindustry); 90 to 180 s at random (Left 4 Dead) | Log wave start times over a 15-minute run | [Mindustry, Rules.java](https://github.com/Anuken/Mindustry/blob/master/core/src/mindustry/game/Rules.java), [Left 4 Dead AI systems, Valve slides](https://cdn.cloudflare.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf) | S |
| Length of one fight | About 30 s | Time from first alert to last enemy down | - | G |
| Smallest change worth testing | 10% or more (the speaker says it is not a hard rule) | Compare old and new value in the change log | [Jaime Griesemer, GDC talk, at 3645 s](https://www.youtube.com/watch?v=8YJ53skc-k4&t=3645s) | S |
| Dodge invincibility | no source found | Frames in which a test hazard does no damage | no source found | - |
| Screen shake size and length | no source found | Peak offset in pixels and time to rest | no source found | - |

## First grey-box test that proves the fun

Put the player, one attack and one enemy on a flat floor without art: 4-frame start-up, 0.05 s hit-stop, and an enemy blow that takes 500 ms to land. It passes when a new player avoids 7 of 10 blows by the third minute and keeps hitting the enemy after being told the test is over.

The pass marks in this test are our proposals (trust G); the build values come from the table unless marked.

## Three most common mistakes

1. Believing that slower attacks alone end complaints about unfair speed. For Honor's team heard the same complaint at 400 ms and at 600 to 700 ms, and also found that the first 100 ms of an attack was skipped over the network. Source: [For Honor, fight system debrief](https://www.ubisoft.com/en-us/game/for-honor/news-updates/3zofBwXiVX8PXzYZv6PBAA/testing-grounds-fight-system-improvements-debrief)
2. Adding a delay that changes from press to press. For Honor's clock alignment added 0, 33 or 66 ms at random; the team replaced it with a fixed 33 ms. Source: [For Honor, input delay](https://www.ubisoft.com/en-ca/game/for-honor/news-updates/4qgcoZf3m61lpWD8GlN4JO/input-delay-in-for-honor)
3. Acting on button release instead of press. The Inversus developer estimates that this alone costs about 0.15 s. Source: [Inversus developer on attack delay](https://www.gamedeveloper.com/design/reducing-perceived-attack-delay-in-inversus)

Which mistakes are the *most common* is our judgement; the sources show that each one happened, not how often.
