# Survival, crafting and roguelike loop

Lives on: Pressure that never stops, a choice under that pressure, and a loss that makes the player want another run.

Trust: **S** = published in the developer's own code, talk, paper or guideline, or quoted from the developer. **P** = press, report or fan wiki. **G** = our guess, no source. **-** = nothing solid found, so no number is given. "Computed" means worked out here from the published values. Pages read in December 2026. These numbers are places to start, not targets to defend.

| What | Number to start from | How to measure it in a running build | Source | Trust |
|---|---|---|---|---|
| Hunger, turn based | Hungry after 300 turns, starving after 450 (Shattered Pixel Dungeon) | Log turns between meals in ten runs | [Shattered Pixel Dungeon, Hunger.java](https://github.com/00-Evan/shattered-pixel-dungeon/blob/master/core/src/main/java/com/shatteredpixel/shatteredpixeldungeon/actors/buffs/Hunger.java) | S |
| Hunger, real time | Empty bar costs 1 health every 4 s; at 18 or more of 20 it heals 1 every 4 s (Minecraft) | Log health against the hunger bar | [Minecraft Wiki, Hunger](https://minecraft.wiki/w/Hunger) | P |
| Time to eat | 1.6 s (Minecraft) | Press to effect | [Minecraft Wiki, Hunger](https://minecraft.wiki/w/Hunger) | P |
| Starting health and natural healing | 20 health, 1 back every 10 turns (Shattered Pixel Dungeon) | Turns from 1 health to full | [Shattered Pixel Dungeon, Hero.java](https://github.com/00-Evan/shattered-pixel-dungeon/blob/master/core/src/main/java/com/shatteredpixel/shatteredpixeldungeon/actors/hero/Hero.java), [Shattered Pixel Dungeon, Regeneration.java](https://github.com/00-Evan/shattered-pixel-dungeon/blob/master/core/src/main/java/com/shatteredpixel/shatteredpixeldungeon/actors/buffs/Regeneration.java) | S |
| Day length | 20 minutes (Luanti by default, also Minecraft) | Stopwatch from noon to noon | [Luanti, defaultsettings.cpp](https://github.com/luanti-org/luanti/blob/master/src/defaultsettings.cpp), [Minecraft Wiki, Daylight cycle](https://minecraft.wiki/w/Daylight_cycle) | S |
| Waves on a timer | Every 2 minutes, the first after twice that (Mindustry) | Log wave starts | [Mindustry, Rules.java](https://github.com/Anuken/Mindustry/blob/master/core/src/mindustry/game/Rules.java) | S |
| Waves at random | 20 to 30 enemies every 90 to 180 s (Left 4 Dead) | Log time and size of each wave | [Left 4 Dead AI systems, Valve slides](https://cdn.cloudflare.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf) | S |
| Calm between waves | 30 to 45 s (Left 4 Dead) | Time with almost no threat | [Left 4 Dead AI systems, Valve slides](https://cdn.cloudflare.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf) | S |
| Bosses and shops | Boss on floors 5, 10, 15, 20, 25; shop on floors 6, 11, 16 (Shattered Pixel Dungeon) | Log health and money on arrival at each | [Shattered Pixel Dungeon, Dungeon.java](https://github.com/00-Evan/shattered-pixel-dungeon/blob/master/core/src/main/java/com/shatteredpixel/shatteredpixeldungeon/Dungeon.java) | S |
| Enemies may appear | No closer than 24 blocks and no farther than 128 from the player (Minecraft Java) | Log spawn distance | [Minecraft Wiki, Mob spawning](https://minecraft.wiki/w/Mob_spawning) | P |
| First set of cards or items to test | 20 to 30 cards and a few basic enemies (Slay the Spire prototype) | Count them before the first playtest | [Slay the Spire, GDC talk](https://www.youtube.com/watch?v=7rqfbvnO_H0) | S |
| Length of a run, share of runs won | no source found | Log both for every run from day one | no source found | - |

## First grey-box test that proves the fun

Build one room with one resource that runs out, one tool to craft and a wave of simple enemies every 2 minutes with 30 to 45 s of calm in between. It passes when 4 of 5 testers start another run without being asked, and when their second run lasts longer than their first because of something they learned.

The pass marks in this test are our proposals (trust G); the build values come from the table unless marked.

## Three most common mistakes

1. Making every item equally strong. Slay the Spire's team wanted each card to be a reasonable pick some of the time, not equal in power. Source: [Slay the Spire, GDC talk](https://www.youtube.com/watch?v=7rqfbvnO_H0)
2. Trusting numbers without watching play. The same talk warns that metrics can mislead. Source: [Slay the Spire, GDC talk](https://www.youtube.com/watch?v=7rqfbvnO_H0)
3. Pressure that never drops. Valve's slides call constant, unchanging combat fatiguing. Source: [Left 4 Dead AI systems, Valve slides](https://cdn.cloudflare.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf)

Which mistakes are the *most common* is our judgement; the sources show that each one happened, not how often.
