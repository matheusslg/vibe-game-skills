# Shared list, for every kind of game

Lives on: A game that runs in time, answers at once, and can be read, heard and played by everyone.

Trust: **S** = published in the developer's own code, talk, paper or guideline, or quoted from the developer. **P** = press, report or fan wiki. **G** = our guess, no source. **-** = nothing solid found, so no number is given. "Computed" means worked out here from the published values. Pages read in December 2026. These numbers are places to start, not targets to defend.

| What | Number to start from | How to measure it in a running build | Source | Trust |
|---|---|---|---|---|
| Frame budget | 33.33 ms at 30 fps, 16.66 ms at 60 fps, 8.33 ms at 120 fps (the last is plain arithmetic) | Worst 1% of frames in the heaviest scene | [Unity, profiling best practices](https://unity.com/how-to/best-practices-for-profiling-game-performance) | S |
| Frame budget on phones | About 22 ms at 30 fps, 35% left idle | Same, after 10 minutes | [Unity, profiling best practices](https://unity.com/how-to/best-practices-for-profiling-game-performance) | S |
| Best case from button to screen | 3 frames: 50 ms at 60 fps, 100 ms at 30 fps | High-speed camera on finger and screen | [Mick West, Programming Responsiveness](https://www.gamedeveloper.com/programming/programming-responsiveness) | S |
| Too slow | 200 ms is called unbearable; the same developer quotes 0.15 to 0.30 s as reaction time | Same | [Mick West, Programming Responsiveness](https://www.gamedeveloper.com/programming/programming-responsiveness) | S |
| Goal for delay in fast games | Below 75 ms; 45 to 60 ms is a better limit than the usual 100 | Same | [Raaen and Gronli, latency thresholds, paper](https://ntnu.no/ojs/index.php/nikt/article/download/5252/4728/20457) | S |
| Text height, console | 26 px at 1080p, 52 px at 4K | Script over all styles at the target resolution | [Xbox Accessibility Guideline 101](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101) | S |
| Text height, PC and phone | PC 18 px at 1080p, 36 at 4K; phone 18 px at 100 DPI, 36 at 200, 72 at 400. Must scale to 200% | Same | [Xbox Accessibility Guideline 101](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101) | S |
| Text on a handheld | No character under 9 px high at 1280 x 800 | Same | [Steam Deck compatibility rules](https://partner.steamgames.com/doc/steamdeck/compat) | S |
| Contrast | 4.5 to 1 for text, 3 to 1 for large text and for icons, 7 to 1 in a high-contrast mode | Contrast tool on screenshots of the brightest and darkest scene | [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [Xbox Accessibility Guideline 102](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102) | S |
| Subtitles | 40 characters a line, 2 lines | Script over the text file | [Xbox Accessibility Guideline 104](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/104) | S |
| Loudness on television and console | -24 LUFS, plus or minus 2, true peak -1 dBTP or lower (game audio guild); European broadcast -23 LUFS | Loudness meter over 30 minutes of play | [Game Audio Network Guild, mix levels](https://www.audiogang.org/wp-content/uploads/2015/04/IESD-Mix-Ref-Levels-v03.02.pdf), [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf) | S |
| Loudness on handheld and phone | -16 LUFS (game audio guild) or -18 (ITU report); the sources disagree | Same, on the phone speaker | [Game Audio Network Guild, mix levels](https://www.audiogang.org/wp-content/uploads/2015/04/IESD-Mix-Ref-Levels-v03.02.pdf), [ITU-R BS.2434](https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-BS.2434-2018-PDF-E.pdf) | S |
| Colour | About 1 in 12 men see colours differently; never use colour alone | Play in a greyscale filter | [US National Eye Institute](https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/color-blindness), [Xbox Accessibility Guideline 103](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/103) | S |
| Flashes | No more than 3 in any one second once they cover over 25% of the screen (broadcast) or over 25% of any 10-degree part of the view (web) | Run a flash analyser on a capture of the brightest effects | [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [ITU-R BT.1702-3](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1702-3-202311-I!!PDF-E.pdf) | S |
| What counts as a flash | A brightness change of 10% with the darker side below 0.8; about 1 in 4,000 people are at risk | Same | [Xbox Accessibility Guideline 118](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118) | S |
| Safe area on television | 5% on each side (Android TV); 60 pt top and bottom, 80 pt left and right (Apple TV) | Overlay the frame on every screen | [Android TV layouts](https://developer.android.com/design/ui/tv/guides/styles/layouts), [Apple, layout](https://developer.apple.com/design/human-interface-guidelines/layout) | S |
| Pointer and touch size | 24 x 24 px at least, 44 x 44 better (web); 48 dp (Android) | Script over all buttons | [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [Android, touch target size](https://support.google.com/accessibility/android/answer/7101858) | S |
| Pause between repeated inputs, as an option | 0.5 s | Hold and tap quickly with the option on | [Game Accessibility Guidelines, full list](https://gameaccessibilityguidelines.com/full-list/) | S |
| Time to first fun | no source found for one number that fits all kinds; phone and role-playing pages give reported values | Stopwatch from start to the first unprompted reaction | no source found | - |

## First grey-box test that proves the fun

Before any art, run an empty scene with one button that flashes a square and plays a sound, and film it: finger to screen must stay below 75 ms and no frame may pass 16.66 ms at 60 fps. Then show one page of text at the sizes above to a tester 3 m from a television (the distance is our guess) and ask them to read it aloud without mistakes.

The pass marks in this test are our proposals (trust G); the build values come from the table unless marked.

## Three most common mistakes

1. Leaving input delay for the end. It grows a frame at a time through the engine, and 3 frames are already the best case. Source: [Mick West, Programming Responsiveness](https://www.gamedeveloper.com/programming/programming-responsiveness)
2. Designing text on a monitor for people on a sofa. The console minimum is 26 px at 1080p, against 18 px on PC. Source: [Xbox Accessibility Guideline 101](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101)
3. One volume slider for everything. The Xbox guideline asks for separate controls, so speech can be raised over music and effects. Source: [Xbox Accessibility Guideline 105](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/105)

Which mistakes are the *most common* is our judgement; the sources show that each one happened, not how often.
