# Lessons: cuts, talk cameras and the order inside one picture

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

What goes wrong between two pictures of a film. All of it comes from one game. Where the camera stands: [film-camera.md](film-camera.md) and [film-shots.md](film-shots.md). How to find such faults: lesson 14 of [what-robots-miss.md](../../robot-playtest/references/what-robots-miss.md).

1. **Tell the engine that somebody who is moved at a cut has jumped.**
   Why: a person was turned by 104 degrees in the picture of a cut. The engine took this for a very fast movement and smeared the person over the first picture of the new shot. The signal "this is a cut" did not help, because it only resets the camera. With the jump named as a jump, the first picture of the next film was clean. (*seen* once)
   Check: search for everything that places or turns somebody under a cut, cars too. The call in Unreal is on the [Unreal page](../../start-a-game/references/engines/unreal.md). What else a person has to forget then: lesson 25 of [walking.md](../../tune-game-feel/references/walking.md).
2. **Let a key press that starts a film take effect in the same picture.**
   Why: in every picture the story had its turn before the player. So everything that a key press began came one picture late: the film, the lamp for the face, the sign that should vanish. The face was dark right after the cut. Now the key press calls the same function of the story once more at the end of the player's turn, with no time passed. In the next film the face was lit from the first picture on, 60.3 against 61.0 in the one after it. (*measured* once)
   Check: write down who has their turn when inside one picture. One more call at one place changes little. Moving whole turns around changes everything. When a face is dark right after a cut, compare the background first: if that is as bright as in the next picture, a lamp came late and the exposure is right.
3. **Do not show two pictures from the same camera place and through the same lens one after the other.**
   Why: the person does something else in the second one, and it looks as if they had jumped. A telephone was suddenly at somebody's ear. (*seen* once) With another picture in between the jump was gone in the next film. (*seen* once)
   Check: a script lists all neighbours in all films with the same place and the same lens. Put another picture between them, or take the second one from another side.
4. **Draw a new camera over the whole length of its picture, not for one second.**
   Why: a new picture was good for 1.2 s. Then somebody's back covered what it was about. A drawing showed it within two minutes, before anything was filmed. (*simulated* once)
   Check: draw the first moment, the last one, and every moment at which somebody has moved. The bodies and the things in the room: lesson 10 of [film-shots.md](film-shots.md).
5. **Let a thing behind a head be hidden for the whole line, or clearly free of it.**
   Why: a coat hook behind a head looked like a hook in the face. (*seen* once) While the person talked, the head moved 11 cm to the side, and 10 cm forward when they looked down. So a shift that is right for one still picture is wrong half a second later. (*simulated*) With cameras on the other side of the room the hooks were free of the head in every shot of the next film. (*seen* once)
   Check: for each camera of a talk list what stands within a few degrees of the outline of the head, and measure how far the head moves during that line. When a small shift makes it neither hidden nor free, change the side and not the centimetres. Then look at the pictures of the other person: lesson 13 of [film-shots.md](film-shots.md).
6. **Do not let a frame or a card fade that belongs to one picture only.**
   Why: while it fades it lies over the next picture. The frame of a camera did that. (*seen* once, gone in the next film)
   Check: in the first picture after the cut nothing of it is left.
7. **Decide who shows a title: the film or the step of the mission, never both.**
   Why: a film put the hero back to where the way had begun. The player walked it a second time, and the name of the place came a second time as well. (*seen* in two builds) With one arrival and one title it was right in the next film. (*seen* once)
   Check: search the whole source for the title: one place shows it. And when the film ends, the hero stands where the player has already been, or further on.
8. **When a planned pose does not show, look for the rule that runs after it.**
   Why: a line had laid somebody's hands on a desk. A general rule, "whoever speaks gets a gesture", took them off again. (*seen* once, the cause read in the code)
   Check: list everything that may set the pose, in the order in which it runs. A planned pose can switch the general rule off for its line.
9. **When the last pose of a clip has to stay, hold it before its fade begins.**
   Why: a finger was to stay on a button. The order to hold came 0.23 s before the end of the clip. But the fade of 0.3 s had begun by then, and the order did nothing. (read in the code) With a fade of 0.1 s it came in time, and the finger stayed on the button in the next film. (*seen* once)
   Check: hold it before "length minus fade", or make the fade shorter. A test that only reads the order of the cues passed this fault, so the stand-in for the engine has to know the fades. Look at all pictures of the shot before you change its end: our note "the hand sweeps past the lens" was only the last part of it.
10. **Let "show this person" and "make this person solid" be two switches.**
    Why: our word for "show" also gave a person walls and ground back. Somebody who has to be inside a solid shape for a shot cannot be shown with it. (read in the code, not seen)
    Check: for each person in a film write down both: can one see them, and do they bump into things?
