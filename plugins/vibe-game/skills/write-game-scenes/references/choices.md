# Lessons: choices inside a film

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

How to build a film in which the player decides something while it runs. Most of this was checked with the game's own code outside the engine and in drawings, not in the running game. What a choice has to change later: lesson 17 of [lessons.md](lessons.md). Trying every order of choices: lesson 25 of [robot-playtest](../../robot-playtest/references/lessons.md).

1. **Let one film wait and then jump. Do not cut it into several films.**
   Why: light, a ringing telephone and the sound of the room go on while the film waits, and no film has to begin in the state in which another one ended. (*seen* once, in the code and in drawings)
   Check: a new picture begins at every place to which one can jump. What a cut shows is made ready 0.3 s before it (lesson 16 of [lessons.md](lessons.md)). After a jump that moment is not played, so look at what stands in the picture then.
2. **Write everything that has to be true after a jump once into each way that leads there.**
   Why: a third answer was added, and one row moved behind its jump. Whoever gave the old answer would have found an empty page. Reading did not find it. A check that plays every way with the game's own code did. (*measured* once)
   Check: for each way the check prints what holds at its end: which things lie where, who stands where, what the player knows. Compare the ways with each other.
3. **Let "skip" stop at the next question.**
   Why: whoever skips a film that has a choice in it loses the decision and never learns that there was one. (found by reading, before it was built)
   Check: press skip at every second of the film. It ends at a question or at the end, never behind a question.
4. **Let doing nothing be an answer, and show that it happens.**
   Why: a player who hesitates has decided too, if one sees it: a screen gets dim and then dark. (*seen* once, in drawings) Without a sign it looks as if the game had stopped.
   Check: wait it out once. Does the picture say that time runs, and what has been decided at the end? When silence is one of the answers in a talk, do not write "say nothing" beside a key. Show the gesture that stands for it. (our plan, not seen in the game yet)
5. **Look at what the picture already shows before you write words beside a key.**
   Why: the thing on the screen had a green button of its own, so the key beside it needed no text. (*seen* once) A key without words also gives less away. An offer to press a key came when nothing was left to be said. One more line was put behind the silence, and the offer was gone, without any error. (*seen* once)
   Check: make a drawing at the moment at which the choice stands there. A drawing from a second earlier, while somebody still spoke, showed a fault that the game does not have. Ask what the offer hangs on before you add a line behind a silence that belongs to the player.
6. **Before new words are recorded, let a script list everything that hangs on a word that goes away.**
   Why: cuts, gestures and looks hang on single words. The words of one scene changed twice while its film was being built. (*seen* once)
   Check: the script names the missing word and stops. It never guesses. Try the whole film once with a made-up recording, one hiss for each word with estimated times. Build, compile and film what has no words while the lines are still being written. The same holds before a whole line goes. One that no code called any more still stood in the lists for acting, loudness and mood, so search its name in the data too, not only in the code. (*seen* once)
7. **Take the seconds after a voice from the voice, never from a number.**
   Why: a scene has to go on when nobody has spoken for two seconds. A fixed second is wrong as soon as the recording changes. (*simulated* once)
   Check: play the scene with a call of 0, 4, 13 and 21 seconds. A gesture that belongs to a sentence ends on a word too: with a slower voice somebody blinked in the middle of it. (*seen* once) Search the code for fixed seconds too, not only the data of the scene: a telephone call ran on numbers in the code, and with new, longer voices the line would have gone dead before the last sentence was over. (found by reading)
8. **Build a gesture that waits for the player from three clips: out, a loop, and the end.**
   Why: one long clip is always too long or too short, because nobody knows when the player presses. (*seen* once, in the workshop)
   Check: press at once, after 5 seconds and after a minute. In a list of orders the walk comes first and the pose after it, because an order to walk can end the pose.
9. **When one part gets new words, read the scenes behind each branch, not only the lines beside it.**
   Why: the clash lay one scene later, in the branch of a new answer: somebody spoke of a thing as still open that had been settled in this branch. (*seen* once)
   Check: for each changed answer read on to the end of its branch and ask of every line: is this still true here?
10. **When the player can start a film at any moment, let the film itself set where everybody stands and which way they look.**
    Why: a film was made for somebody who faces one way. Later a new scene was put in front of it, and at its end this person turns round. Whoever pressed the key in the seconds of that turn saw the person from the wrong side, and the edge of the picture went through the head. (*seen* once, in a test run) With the person turned at the cut the picture was right in the next run. (*seen* once, in the game, at one moment)
    Check: whenever something new is put in front of a film, ask of each film after it: from which second on is it no longer true what this film takes for granted? Press the key late on purpose, at several moments, not only at once. Where the film cannot be put right, do not offer the key at that moment. For jumps inside one film: lesson 2.
11. **Before a line moves to another point in the script, read it after every line that can come before it there.**
    Why: the same words in the same voice were kind after one line and a threat after another. (*seen* once, by reading) The line was kept for the one way on which it fits.
    Check: write down every way that leads to this point, with the lines that the code adds in between. Read the line after each of them: does it still mean the same?
12. **When a rule of play changes, search all words the same day for what it makes untrue.**
    Why: how often the player has to do a thing was changed. One spoken line still counted the old number, and now it was false. Somebody who had not written it noticed, and we had not. (*seen* once)
    Check: search spoken lines, texts on the screen, papers in the game and the documents of the story, for the number and for the thing itself. Let a character name a thing and not a number: "some of the sheep got out" stays true when "eleven sheep got out" does not. (an invented example)
13. **When a line goes and its look or its pause is to stay, keep it as a line without words.**
    Why: the words went, and the look and the pause behind them were to stay. So the line kept its row, with its seconds and its cameras, and only the voice is gone. The tool that makes the faces stopped at it, because a line without words had no mood. (*seen* once; the silent line itself is not seen in the game yet)
    Check: put one silent line into the test of every tool that reads the list of lines: voices, mouths, loudness, subtitles, mood.
14. **When a place or a person gets another name late, search for everything that hangs on the old one, not only for the name.**
    Why: a name was changed after the lines had been recorded. It was spoken in several of them, typed on one paper and written by hand on others. Cuts and gestures hung on the spoken word, and in one place a sound came right behind it. (*seen* once; the new lines and papers are not seen in the game yet)
    Check: which of the lines does the game really play, in every branch? Only these are recorded again. Read the times of the words anew: a cue on a word that is gone can fail without an error. A longer name may run into the next sound, and two letters more may not fit into a line of handwriting. Let a script search the word times of all recordings for the old name. Run it on the old recordings first: it has to find every place that you know, because a recogniser often writes an ordinary word for a rare name, and times that were made from the script say nothing about the sound. Only then does "none left" at the end mean something. How to make a voice say a rare name: lesson 18 of [sound.md](../../build-game-assets/references/sound.md). Look the new name up before all this: lesson 12 of [clues.md](clues.md).
