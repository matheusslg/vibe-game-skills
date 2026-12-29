# Lessons: story, missions, cutscene camera

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

1. **Ask of every scene: why is this person here, who told them, and why does nobody act on what they know?**
   Why: these questions found four gaps. A separate reader found 12 in other scenes, while all tests were green. It came back: a passer-by came for a chat right after something alarming that they must have seen, and the person who watched the film asked why they did not call for help. (*measured*) Later the hero got another job, late in the project. The same questions, asked of everything that hung on the old one, found four holes, among them two people who now had to know each other. (*seen* once, on paper) A list of all people was made from the bodies in the project. It missed the first person the player meets, who had borrowed the body of a passer-by and could walk past as a stranger on the same night. Elsewhere somebody without a name looked like somebody with one, so the player could have connected a clue with the wrong person. (*seen* once each, by reading)
   Check: a table with one row for each scene and no empty answer, also for people who only pass by. List people by scene and line, not by their files; nobody the player has to recognise shares a body. After a late change of who somebody is, search all texts for the words of the old role: lines, tools, clothes, keys, reasons to be there.
2. **Give each character one want, one secret and one way of talking before you write a line.**
   Why: two people called the first dialogues dull. Polishing the text repaired sentences, never the scene. (*seen*)
   Check: hide the names; a reader can tell who speaks. Start with at most 120 characters a line, four or five lines a talk.
3. **Add up every second in which the player cannot act.**
   Why: six panels of 4.5 s cost 27 s, and two talks ran 26.5 and 41 s. After the cut, watching was 15% of the story. (*measured*) Do not guess the length from the number of words: that said 2 minutes for one scene. A computer voice that read every line, scaled to the pace of a real recording, said up to 3:25. (*simulated* once, no actor has read it yet)
   Check: no stretch over 60 s without control, no talk over 25 s. Let a computer voice read a scene before you plan its length.
4. **Let the game save one picture for each shot, and look at all of them.**
   Why: five minutes showed a tool held upside down, a burnt face and a back hiding the speaker. The log had no error. (*measured*) Another film, with its tests green, showed text across a face and a dark tool in front of a dark wall. (*seen*) Asked for the five moments that look least like a real actor, with second, cause and who can repair it, a colleague came back with five, and three more beside them. (*seen* once) Two films lay for a day with "0 jumps of the camera" and nobody had looked at them. They showed a pole across the picture for 25 s, two texts on top of each other and a hero who stood still for 6 s. (*seen* once) In the first talk of a game the door beside the speaker had one number, and the title of the scene named a room with another. (*seen* once) Asked for the five worst places where something is there in one picture and gone in the next, a colleague named five in a single step of the game, three from the film and two from the code. No test had reported one. (*seen* once)
   Check: every shot has a picture from the current build, seen at full size, with the text on. Read every number, name and date in the picture, and compare it with the words. For a film ask one such question at a time, not "is it good?". A film counts as a test only when the name of whoever looked at it stands beside it.
5. **Stop the clock and all enemies while a film runs, and afterwards give back everything the player had.**
   Why: watching cost points, enemies noticed a hero who could not move, and after one scene something the player had been using was gone. (*seen*)
   Check: play and skip each scene; clock, camera, place and everything in use are as before.
6. **Place a talk camera by numbers, and wait until the player stands still.**
   Why: 75 cm was too close, and the figure needed up to 1.4 m to stop and covered the face. 120 cm behind, 58 to the side and 36 degrees worked. (*measured*)
   Check: try 192 standing places for each talk by script; the speaker's face is free in all.
7. **Test talks at the distances that real players use.**
   Why: a player 60 to 75 cm away covered half of the speaker's face; the robot always stood farther off. (*simulated*)
   Check: distances from 60 to 228 cm, all around.
8. **Test for things close to the lens, not only on the line of sight.**
   Why: all scenes passed. In one, an object 1.4 m from the lens covered a third of the picture for 1.5 s. A 3 m rule found exactly that object. (*measured*) Another camera was proposed on grey figures alone; with the room around them it stood behind a wall. (*seen*) For a room that is not built yet, 14 cameras were tried on the floor plan: a window moved by 30 cm let one person see 50% of it instead of 25. (*measured* once, on the plan) Pictures that hung in front of a face were raised by 6 cm. The face was free, but the close-up of the same pictures had a height of its own and now cut off a head. (*seen* once)
   Check: nothing at lens height nearer than 3 m in view. Choose cameras with the walls of the room in the picture, if you can before it is built, and look at several moments of the movement, not only at its strongest. When one person has changed places, look at the faces of all others again. When a thing has moved, search for every camera that looks at it, also in changes that still wait, and look through each.
9. **Hide everything that moves by itself between lens and face in shots with a long lens.**
   Why: the shots were tested in an empty scene. In the full game something covered the speaker or a third of the picture. (*measured*)
   Check: play each shot of 50 mm and longer inside the living world, for example with the other dancers at a ball.
10. **Check the framing in the widest and in the narrowest picture you support.**
    Why: "nothing hides the main object" was wrong: the tool drew 16:9, the game showed more at 21:9. (*measured*)
    Check: draw each shot in both; what matters lies in the narrow part.
11. **Refill what a step needs at its checkpoint.**
    Why: a supply was refilled only after a restart. Who had used it up earlier began the next step without it and had to fail after 17 s. (*measured*)
    Check: enter every step with empty pockets; it can still be finished.
12. **Bind a state to the thing it belongs to, never to "the last one used".**
    Why: a state was looked up through the last object used, not through its owner. A second object of the same kind could then finish the step wrongly. (*seen*)
    Check: play each step once with a second object of the same kind, for example two keys or two chests.
13. **Let an interrupted action finish or start again, never end half way.**
    Why: a hit during "pick up" threw away the end of the action. The item never counted and the step could not go on. (*seen*)
    Check: interrupt every action once with a hit, a menu and a restart; the step still completes.
14. **Reset a counter only after its last reader.**
    Why: a step set a counter to zero on entry, so a penalty of 18% was charged even for a perfect run. (*measured*)
    Check: play one perfect run; the grade is perfect.
15. **When the player answers in a talk, show what was claimed and let them choose what the hero will say.**
    Why: in one scene the player had to answer false claims with things they had found. The claim stood in a subtitle and was gone. The things were numbers on keys, and what each one proves could be read only with the thing in the hand. A wrong one taught nothing. The first real person had 8 of 11 wrong and called it random. (*measured* once, one person) In the new form the claim stays on the screen, with two or three whole sentences to choose from, one press, and a wrong one is answered and struck out. A robot has played it, no person yet. A reader who watched these films as a stranger found three faults: nothing said that the second mistake shuts the subject for good; after it the other sentences stayed white for 3 to 4 s, as if one could still choose; and twice a good proof counted as a mistake. (*seen* once)
    Check: after the first round somebody who has never seen the scene can say what they are doing. Count the wrong answers in each round: they fall. After the first mistake the screen says what a second one costs. What can no longer be chosen turns grey at once. For each "wrong" sentence, ask whether an attentive player could be right with it.
16. **Have everything that a cut shows for the first time ready before the cut: 0.3 s, effects 2 s.**
    Why: started 0.1 s before the cut, a wet floor showed as a pale slab; a tool and a car, made at the cut itself, were missing for one picture. A script found ten such late starts in six films. Small models were coarse for 1 to 3 pictures, until all but the biggest stayed whole in memory. (*measured*; 0.3 and 2 s are our choice, and the ten new starts have not been seen yet)
    Check: a script over all film lines refuses late starts, except for whoever is still in view before the cut. Then look at the first 3 pictures after each cut.
17. **For each choice in the story, list what must be gone in the other branch.**
    Why: in the ending in which nobody was hurt, the blood of the other ending still lay on the floor. It stayed there for several builds. (*seen*)
    Check: the same place in the first second after each branch, side by side: things, stains, sounds, clothes, words.
18. **Give a pose that the player can hold a camera of its own.**
    Why: in half a second of film a raised arm hid half of the face and the tool. When the player can hold that moment, it is the picture they look at for as long as they like. (*seen*; the new camera is not built yet)
    Check: stop at the held moment: face, hand and tool are free. After 20 s the body still breathes.
19. **Write one row for each line before anybody records it: what the speaker wants, what they hide, the strong word, what changes in the listener.**
    Why: 177 lines had been recorded when the first such table was made. It found 13 places that rang false. In one, an early line spoiled a later reveal. (*measured* once)
    Check: no empty cell. A line for which the row cannot be filled is cut or rewritten.
20. **Hang mouth, face, hands, cuts and the listener on the times of single words, never on seconds typed by hand.**
    Why: a person said that the people in the game felt like dolls and that their mouths did not move with the voice. In the code of seven lines stood fourteen typed times that fitted one recording only; new voices would have made them all wrong. (*measured* once, by counting; the new way has not been seen in a game yet)
    First values, our own choice and not measured: breath 0.3 to 0.5 s before the first word; the face changes 0.2 to 0.4 s before the word that carries it; a gesture is strongest within 0.1 s of the strong word; the listener answers 0.2 to 0.5 s after the word that hits.
    Check: a script reads the time of each word from the recording. Shift only the audio by 0.1 s and keep the old word times: the check must fail. Read the times again: it must pass.
21. **Plan who is in the picture when a line hits. Often it is the one who hears it.**
    Why: a long talk was shown through the eyes of one speaker, so the listener's reaction was never visible. In a later film a lie was told over two photographs: for 10.8 s nobody was in the picture, because the camera turned to the speaker only when a thing was laid down. (*seen* once each)
    Check: every line over 2 s has a visible answer of the listener. Watch each scene once only for who is in the picture while each line is spoken. Without sound, a stranger can say when it hit.
22. **When a line is skipped, everything that belongs to it stops: voice, movement, camera, sound.**
    Why: the text was gone and the voice went on. In the same talk a rule made for people in the street, "a gesture only now and then", also counted for the scene, so an important line had no movement at all. (*seen* once, in the code)
    Check: skip each line right after its first word; 0.1 s later nothing of it is left. Play the scene twice: the same movements.
23. **When the player solves a puzzle by choosing, let the clues fit a second answer too, and let something the player can find rule it out.**
    Why: a puzzle had one possible answer, so the choice cost nothing. A second one was written, and a check step by step found six things about it that did not hold. (*seen* once; the idea is an old rule of mystery stories, see [these writing skills](https://github.com/jtydhr88/screenwriting-skills), mostly in Chinese)
    Check: write both readings beside each clue, and what the player loses by being wrong. For example two dragons that could have burnt the field.
24. **Let the strain of the voice move lids, brows and jaw. A tool that makes speech from sound may move little more than the lips.**
    Why: in a line shouted in panic the tool opened the jaw to 0.16 to 0.23 of its range and never drew up the lids, so the person looked only surprised. Loudness did not help: the recordings are levelled, and the shout was no louder in the file than a cold, quiet line. Driven by how far the voice goes above the speaker's own pitch, the jaw reached 0.70 and more at six of seven stressed places; at the seventh an m closes the lips. In two other lines the tool closed the lips at only 6 of 12 and 4 of 6 places; after the repair at all of them. (*simulated* once, on the curves; not seen in a game yet)
    Check: a quiet and a shouted line of the same speaker side by side: lids, brows and jaw differ clearly. The lips still close on m, b and p: count it on the curves before you film. With the voice moved by three pictures the count must fail.
25. **Measure that somebody who only stands is alive.**
    Why: a person said twice that figures looked like dolls. A standing clip had passed the check of all joints and looked the same in eight pictures over 8 s: its hips moved 0.0 cm. In a clip recorded from a real person they move 0.8, in the new one 6.5, because the weight goes from one leg to the other. Of 35 loops of all kinds measured after that, four held completely still for 0.8 to 6.5 s. (*measured* once, on the clips) In a film of the running game a listener stared for 8 s without a blink or a breath, and a speaker said the hardest lines, 12.5 s in all, in one pose: nobody had given these lines a movement. (*seen* once; the repairs are not in the game yet)
    Check: a script lists every line for which speaker or listener has no movement. For each loop print how far hips and head travel and the longest time in which nothing moves. Our own limit is 0.5 s for everybody who is seen close.
