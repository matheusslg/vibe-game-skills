# Lessons: sound

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

1. **Measure loudness in a recording of the game, never in the files.**
   Why: voices were planned 6 dB above the rest and measured about 1 dB. Mono sounds without a place played 6 dB lower than thought, and menu music and background noise had been forgotten. (*measured*)
   Check: record each important moment; compare voice and rest between 300 and 4,000 Hz.
2. **Fit the sound to the moment you see.**
   Why: a door took 1.6 s, but its thump came at 1.24. The sound was made again with the thump at 1.60. (*measured*)
   Check: mark the peak in the sound and the event in the movement; the same time within one or two frames.
3. **Test speech with a speech recogniser in the loudest scene.**
   Why: voices raised by a quarter cut wrong words in the loudest scene from 6.6 to 4.0%; in a quiet one they stayed at 2.9% (26 lines). (*measured*)
   Check: wrong words in noise stay close to the quiet value. A recogniser guesses by sense: it wrote an ordinary word for a similar rare one in every take. A second check without a language model, which scores the letters (wav2vec2 with CTC loss), decided it: 11 for the right word against 26. The first finds words too many, the second words that sound wrong. Listen to names at the very start of a line: they were unclear in 3 of 6 takes. (*measured* once)
4. **Turn down groups while somebody speaks, and never drop a voice.**
   Why: other sounds go down 8 to 9 dB in 0.15 s and return in 0.6 s. A limit of 32 sounds removes far and unimportant ones first. (*measured*)
   Check: count the sounds at the busiest place; every line can be heard.
5. **Read back what an echo really does.**
   Why: an echo lay 22 to 28 dB under the step and nobody could hear it, because the engine's scales were misread. Repaired: a room -16.6 dB, a hall -12.0. (*measured*)
   Check: record one step in each kind of place; the places differ, open air has none.
6. **Search the sounds you already own before you buy or generate.**
   Why: most gaps in a long wish list were recordings that no code played, or played too quietly. 0 paid sounds were needed. (*measured*)
   Check: list the files that no code plays. For a sound that you do not have, look for a recording of the real thing first: a paper cup does not sound like a ceramic one. Free sound sites refuse many searches at once; one every 5 s went through. (*seen* once)
7. **Choose a voice by its hardest lines (loudest, quietest, most emotional) before you record the rest.**
   Why: 177 lines had been recorded with free voices. A person called them robotic, without feeling. Seven lines from another service, the hardest among them, two takes each, brought a yes within an hour. Now all lines have to be recorded again, and the mouth movements made from the old ones are lost. (*measured* once) Two voices can also be too alike. In a comparison by computer one voice in two lines scored 0.50 to 0.85, two different voices at most 0.46; two people of the first choice scored 0.66. (*measured* once, heard by nobody yet)
   Check: the person has heard these seven lines in the scene before line eight is recorded. Read before the test whether the voice may be used in a game that is sold. People who meet stay under the limit that your own recordings give. Name the price with second takes; we plan 18% more. Two takes of each scene were enough for 27 scenes: choose by nearness to the voice that the person already has, then by pace. (*measured* once)
8. **Give the strongest moment of a scene its own list of sounds, and show a film for judging only with all of them.**
   Why: a person missed both sound and tension in the most dramatic moment: no voice, no breath, no sound of the things that moved. Another film looked like a pointless stop, because its only clue was a sound and the recording was silent. (*seen* once each, in one game)
   Check: the game writes the name and time of each sound into the log, and a script lays them under the recording. For the strongest moment four entries: breath, voice, things, the quiet after it.
9. **Write beside each spoken line who may say it, and let a test compare the speaker with the voice.**
   Why: men in the street called out with a woman's voice. While that was repaired, two more wrong pairs turned up in the code, one of them a guard with a line written for a passer-by. (*seen* once) The test has run now: 60 calls in one run and no wrong pair. We have not seen it turn red yet.
   Check: the log names speaker, line and voice for every call in the street; a wrong pair is red.
10. **Never choose a sound by the best score of a classifier. Look at its spectrogram, and let a person hear it.**
    Why: two recordings that a classifier liked best as "squeak" were shoes on a floor, with people talking softly behind them. The spectrogram showed the voices, the score did not. (*seen* once)
    Check: for each new sound one picture of the spectrogram and one yes from somebody who has heard it. Until then the list says "heard by nobody".
11. **Keep single events out of a loop that runs by itself.**
    Why: the sound of a room, 40 s long, had nine drops of water in it and ran from the start of the game. So a drop could fall on anything the player did, and nobody could say when. The list said "three drops": it meant three recordings. Now the loop is only air, and the game lets single drops fall, 2.5 s after the player's last stroke of work at the earliest. In 3,000 runs none fell on a stroke. (*simulated* once, heard by nobody yet)
    Check: the loop alone holds nothing that a person could count. Every single sound stands in the log with its time.
12. **Before you pay for a list of lines, prove that the game plays each one, and rehearse the whole day with silent stand-ins.**
    Why: of 204 lines four were played by nothing, 354 credits. Three were left out; for the fourth the missing scene was written. Then silent voices of half to one and a half times the length ran through all scripts. With a short one a gesture began before its line, with long ones eyes turned away too early, and one movement hung on a word that the new text no longer had. All of it was repaired before a single line was recorded. (*measured* once, on the files; the real voices are not there yet)
    Check: a script prints for each line the place that plays it; 0 without one. The rehearsal takes the lengths 0.5, 1 and 1.5 through every step, from the recording to the last table, and refuses to write anything when one step fails.
13. **Bring a scene with quiet and loud lines to its loudness with one fixed gain and a limiter, not with an automatic leveller in one pass.**
    Why: one pass of ffmpeg's `loudnorm` turns the quiet lines up and the loud ones down while it runs. A talk with quiet and with shouted lines kept a loudness range of only 3.6 LU; with one gain for the whole scene and a limiter it kept 6.8. (*measured* once, on one recording)
    Check: measure the loudness range (LRA, for example with ffmpeg's `ebur128`) before and after: it stays nearly the same. Then listen to the quietest line beside the loudest. Measure very short lines beside the other lines of the same speaker: under 1.3 s they came out 4 to 5 dB too loud. (*measured* once)
14. **When a line sounds too soft, check first that both its ends are there.**
    Why: one line was 11 dB softer than the others of its speaker, and the order was to turn it up. That would have been wrong. Two speakers had been recorded in one take, and the cut between them went through the word: 0.22 s of it was in one file, the rest at the start of the next speaker's. So a script searched every file in its take by the sound itself. It found 227 of 306, and 16 files from four takes were cut wrong. Cut again from the same takes, the line was as loud as the others. (*measured* once; no person has listened to the new cuts yet)
    Check: compare both ends of each file with its take; the cut lies in the quietest place nearby. A speech recogniser that writes down what it hears finds a cut word too.
15. **When a line is recorded or cut again, make everything anew that came from the old one, and let one command list it.**
    Why: a mouth clip was older than its newly recorded voice. Only a rehearsal of the hand-over on a copy stopped at it. Some hours later eight lines of one speaker were cut again, and all eight needed new mouth clips. (*seen* once) It came back when two lines were only made shorter: their mouth clips still had the old length and the old beginning. A comparison of all 100 clips with their voices found these two and no other. (*measured*, came back)
    Check: each thing made from a line keeps a fingerprint of all it was made from: the voice, the times of its words, the mood. One command prints the names of those that no longer fit; none are left before a build. A second, simpler check compares the length of each voice with the length of its mouth clip. Besides mouth clips, think of loudness, times of words and lengths of shots. List the clips of the body too, each with its second and the word it hits.
16. **Let sound alone hold a dark picture for about 10 seconds, not longer.**
    Why: 26 s of black and 17 s behind shut slats read well in the list of shots and were too long in the film. (*seen* once) About 10 to 12 s in the dark, or 10 s of an empty room, still felt tense to us; after that one thinks that the game hangs. (a judgement, from films) A sound that goes on can also say "safe now": while the car can still be heard driving off, the hero may already come out. That saved 8 s of an empty room. (*simulated*, not seen in the game yet)
    Check: write the seconds without a picture into the list of shots. Over 12 there is something to see.
17. **Give each voice that somebody has to choose a file and a button of its own.**
    Why: three voices for one person were sent as three separate sounds, one press for each, because the page with the question could show only pictures and links. The answer was there within five minutes. (*seen* once) One long file with time marks makes the listener search, and without a player on the page nobody can jump to a mark. (a judgement)
    Check: every choice plays with one press, and all say the same lines at the same loudness. The name on the button is the name in the list, so that the answer cannot be misread.
18. **Do not write a name or a very short word in capitals when a voice service is to stress it.**
    Why: a name and a word of two letters stood in capitals. The service spelled both of them letter by letter, in all three takes. Written normally, all 18 words of the line were right. (*measured* once, with a speech recogniser)
    Check: capitals only on ordinary words of four letters or more. Two cheap signs: the recogniser writes single letters, or a short word lasts longer than a second. Every take goes through this before anybody listens. Count the words: a line of one word was spoken twice in 2 of 4 takes. (*measured* once) A rare name goes into the text for the voice the way it sounds, and the subtitle keeps the real spelling. With that it was right in every take. (*seen* once)
19. **Give a voice service directions that nobody could say aloud.**
    Why: directions in square brackets were spoken before the line in 3 of 4 takes when they were phrases, and in 0 of 4 when they were plain adjectives. (*measured* once, with one service)
    Check: "[low, sudden]", never something that could be a sentence of the character. Every take goes through a speech recogniser that counts words too many. A note above every line, "what does this person want right now?", makes it easy to choose the few directions. (*seen* once)
20. **After a long take has been cut into lines, listen to every finished file by itself.**
    Why: a whispered last word lay so low that the cutter took it for silence and gave it to the next speaker. A check of the whole take did not find it, because all the words were there. (*seen* once) A breath that had been asked for at the start of a line landed at the end of the line before it, because the cut was put into the longest silence. (*seen* once)
    Check: a speech recogniser goes over each file: one word too many in one, one too few in the one before. A file that is longer than its last word, with a quiet sound at the end, may hold the breath of the next line. Print the loudness in steps of 0.1 s, set that cut by hand, and read the word times of both lines again.
21. **Before you pay for a new take because of a wrong word, ask a second recogniser that knows only sounds.**
    Why: a speech recogniser guesses by the sense. It wrote a common word in the place of a rare one that sounds nearly the same, and "signed" for "sign", in every take. (*seen* once)
    Check: a model without a language part scores how well each of the two spellings fits the same sound, and the better one wins. For a line of one word both tools can be wrong: look at the resonances of the vowel, or let a person hear it.
22. **Measure the silence between two lines from the last sound to the first sound, not from file to file.**
    Why: each of our voice files has air at both ends, about 0.1 s in front and 0.2 s behind, and nobody had counted it. What one hears is the air, the pause after one line, the pause before the next, and air again. At 62 of 158 places the pauses set by hand were about half a second too long. The ends of words that a recogniser gives were wrong by up to 0.3 s as well, because they stretch into the pause. (*measured* once each)
    Check: have the whole scene spoken in one go and write down the real silences between its lines. Set the pauses from these.
23. **When you put a sound in front of a voice, move all its word times by the same length.**
    Why: the click of a radio was put before a line. All its word times were then 0.14 s too early, and the next line did not fit. (*measured* once)
    Check: compare the length of each finished file with its list of times. The first word in the list begins where the voice begins in the file, not where the file begins.
24. **Let a film that is made picture by picture record the real sound of the game.**
    Why: such films had only voices and single sounds that were laid under them afterwards. Rain, rooms, music, echo and the stepping back behind a voice were missing, and between two lines it was silent for 1 to 3 s. Nobody had noticed until it was measured. Unreal can work out its sound step by step with the pictures, without a loudspeaker (how: the [Unreal page](../../start-a-game/references/engines/unreal.md)). The first film had 43.01 s of sound for 43.00 s of picture. (*measured* once)
    Check: sound and picture are equally long. Then measure what nobody has to listen to: silent gaps, peaks, voice against the rest (lesson 1). Whether it sounds good still needs a person.
25. **When a sentence has to run on, compare the longest stop inside it in each take.**
    Why: two takes of twelve lines had the same words. A speech recogniser gave the time of each word, and a short script listed every stop inside a sentence longer than 0.18 s. The take whose longest stop was shorter won, so the choice was made in minutes. (*measured* once; no person has listened to the chosen ones yet)
    Check: this is a first sieve only. A recogniser stretches the ends of words into the pause (lesson 22), so it shows a stop too short or not at all: measure the loudness in the take that won. Then check each name in the way of lesson 21. After a direction that asked for a softer voice the recogniser no longer heard the first consonant of a name. (*seen* once)
