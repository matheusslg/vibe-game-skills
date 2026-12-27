# Story sequence, guided missions with scenes

Lives on: The player understands what just happened, wants to know what comes next, and is never left waiting to play.

Trust: **S** = published in the developer's own code, talk, paper or guideline, or quoted from the developer. **P** = press, report or fan wiki. **G** = our guess, no source. **-** = nothing solid found, so no number is given. "Computed" means worked out here from the published values. Pages read in December 2026. These numbers are places to start, not targets to defend.

| What | Number to start from | How to measure it in a running build | Source | Trust |
|---|---|---|---|---|
| Subtitle size | At most 40 characters a line and 2 lines (Xbox); 42 characters (Netflix) | Script over the text file: longest line, number of lines | [Xbox Accessibility Guideline 104](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/104), [Netflix English timed text guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide) | S |
| Subtitle speed | 160 to 180 words a minute (BBC); up to 20 characters a second for adults, 17 for children (Netflix) | Characters divided by seconds for every line | [BBC subtitle guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/), [Netflix English timed text guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide) | S |
| Subtitle time on screen | At least 5/6 s, at most 7 s | Same script | [Netflix timed text, general rules](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements) | S |
| Subtitle against voice | No more than 1.5 s early or late | Compare voice start with text start | [BBC subtitle guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/) | S |
| Pause between two speakers | 187 ms on average, 168 ms in the middle, in real phone talk | Measure silence between lines in the audio | [Turn-taking in conversation, paper](https://www.frontiersin.org/articles/10.3389/fpsyg.2015.00509/full) | S |
| Length of one shot | Below 4 s in films after 2000, about 10 s in the 1930s and 1940s | Scene length divided by number of cuts | [Film shot length, paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC3485803/) | S |
| Rest after a peak | 3 to 5 s more at full pressure, then 30 to 45 s of calm (Left 4 Dead) | Mark pressure on a recording, time the calm parts | [Left 4 Dead AI systems, Valve slides](https://cdn.cloudflare.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf) | S |
| One fight inside a mission | About 30 s | First alert to calm | - | G |
| One sitting | 37 minutes on average for Half-Life 2 Episode One, 27 minutes for Episode Two | Log session start and stop | [Game Developer on Valve's Episode One numbers](https://www.gamedeveloper.com/game-platforms/steam-stats-surprise-over-episodic-content), [Jesper Juul on Valve's Episode Two numbers](https://www.jesperjuul.net/ludologist/2007/11/16/half-life-2-episode-two-stats/) | P |
| Length and share who finish | 4 h 56 min on average to finish Episode One; 22.87% of downloaders did (Valve suspected a data error) | Log the last scene each player reached | [Game Developer on Valve's Episode One numbers](https://www.gamedeveloper.com/game-platforms/steam-stats-surprise-over-episodic-content) | P |
| Refund line on Steam | Under 2 hours of play, within two weeks | Check what a player has seen at 1 h 59 min | [Steam refund rules](https://store.steampowered.com/steam_refunds/) | S |
| Longest scene without control; seconds for a timed choice; time between checkpoints | no source found | Log all three per scene and ask testers where they reached for the controller | no source found | - |

## First grey-box test that proves the fun

Build one mission of 5 minutes with boxes and subtitles only: a goal, a walk, a 30 s fight, 30 to 45 s of calm and one scene. It passes when 4 of 5 testers can say who wants what and why right after it, and no tester presses skip or puts the controller down.

The pass marks in this test are our proposals (trust G); the build values come from the table unless marked.

## Three most common mistakes

1. Subtitles that split badly or run late. Check the limits above with a script, not by eye. Source: [Xbox Accessibility Guideline 104](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/104), [BBC subtitle guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/)
2. Pressure without rest, or rest without end. Valve's slides call constant combat fatiguing and long inactivity boring. Source: [Left 4 Dead AI systems, Valve slides](https://cdn.cloudflare.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf)
3. Saving the best for an ending few people reach. Valve counted 22.87% finishing Episode One, with a warning that the data may be wrong. Source: [Game Developer on Valve's Episode One numbers](https://www.gamedeveloper.com/game-platforms/steam-stats-surprise-over-episodic-content)

Which mistakes are the *most common* is our judgement; the sources show that each one happened, not how often.
