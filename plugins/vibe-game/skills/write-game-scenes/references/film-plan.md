# Lessons: planning a film before its place is built

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

Cheap checks with numbers and grey boxes, before anybody builds a place, sews clothes or records a movement. All of it comes from the plan of one film. Lessons 11 to 14 were seen in trial films. Read the rest of this page as arithmetic, not as experience. The numbers are ours, the things in the examples are changed. Drawing a shot with finished models: lesson 1 of [film-camera.md](film-camera.md). Which picture tells it: [film-shots.md](film-shots.md).

1. **Work out the angle between the lens and a face for the point at which the person looks.**
   Why: somebody looks at a lighthouse for most of a long take. With the place as it stood in the script, the face would have been turned 131 degrees away from the lens, and one would have seen an ear. The accepted storyboard showed the face all the same, because a drawing does not follow the plan. With the lighthouse at another place it is 74 degrees. (*simulated* once)
   Check: three points on the plan for every long take: the lens, the eyes, and what they look at. At 90 degrees one sees the face from the side, and beyond that it goes. The eyes can take over a part, we counted 25 degrees. As long as nothing is built, move the place and not the camera.
2. **Look at grey boxes from your table of distances through the real lens before anybody builds.**
   Why: the table and the storyboard both looked right. Six pictures of grey boxes, made from the same table in under a minute and without the graphics card, showed three faults: a gauge that one has to read was outside the picture, a rail stood in the way, and no light reached a face. (*simulated* once) The figures in these pictures looked straight ahead, so the fault of lesson 1 was not to be seen in them. It was found on paper.
   Check: for each picture write down first what one has to see in it, then look. The lens stands where the plan puts it, with its real angle, and the planned lamps are in the scene. (the quick drawing of lesson 1 in [film-camera.md](film-camera.md) has no lamps) Turn the head of each figure to what the person looks at in the scene.
3. **Keep all numbers of a place in one small file, and let every drawing read that file.**
   Why: the plan and the grey look read the same file. After the first look the place was laid out anew, and both were right again as soon as the file was. (*seen* once) The script that builds the level is to read it too. (planned)
   Check: beside each number stands who set it. A number that is typed in a second place is forgotten at the next move. Two drawings from one wrong file agree with each other, so hold a few of its numbers against the real thing: the height of a seat, the width of a door. For things that move with a clip: lesson 7 of [patches.md](../../split-game-work/references/patches.md).
4. **Before you promise the light of a storyboard, name the lamp that can make it.**
   Why: a drawing lights everything as it suits the picture. Think of a ferryman in a low cabin at night, with one lamp on the shore. The edge of the roof lets that light onto the face only when it comes in at about 19 degrees or lower, and the edge of the window lets it onto the bench only from about 35 degrees on. No single lamp can do both. (*simulated* once)
   Check: for each lit thing in the drawing write down its lamp and the light that arrives there, in lux. What no lamp reaches gets a second lamp, or you decide that it stays dark. Ask the same of what lies behind a gesture: a dark hand before a dark night cannot be seen. Lesson 22 of [film-shots.md](film-shots.md) is about the side of the camera.
5. **Follow every thing in a hand, and every person on their way, from second to second.**
   Why: a hand had to come up empty, and it still held what it had taken almost half a minute before. And a large thing stood right on somebody's way. Both were found only like this. (*seen* once each, on paper)
   Check: one row for each thing: from which second it is in which hand, or where it lies. One line on the plan for each person: what stands on it?
6. **When two gestures answer each other, write down who begins and by how much, and do not move the camera while both are in the picture.**
   Why: in the written directions one person answered a sign before the other one had given it. (*seen* once, on paper)
   Check: show the scene without sound to somebody who does not know it: who began? In our plan the answer begins 0.45 s after the sign, and then the camera does not move for 1.1 s. (our own choice, not filmed yet)
7. **When the camera swings from something near to something far, let both ends of the swing be points at the same distance.**
   Why: the point at which the camera looks ran in a straight line from a face close by to something 20 m away. In a single picture the view turned by up to 20 degrees. Our game takes a jump of more than 2.4 degrees for a cut. (*simulated* once)
   Check: keep the two directions and put both points equally near, ours 90 cm before the lens. That is good for a swing of up to about 90 degrees, where the middle turns only a quarter faster than the average. (worked out) For a wider one turn the direction by its angle, because the line between two such points comes too near to the lens. The focus gets a distance of its own. Print the largest turn within one picture, at 30 and at 24 pictures a second: a movement that is still a movement at 30 can count as a cut at 24.
8. **When a scene is played as a finished video, do in the engine only what is in the room, and the rest on the finished pictures.**
   Why: shaking, tilting, blur, grain and brightness are only picture. There they need no code in the game, and one can change them without filming again. What is in the room stays in the engine: the zoom, a door, rain, light. (tried on one old picture only)
   Check: film it larger than you need it, ours twice as wide, and let a script work out for every single picture that no edge shows when it is turned. Voice and noises can stay live in the game. How the two stay together in Unreal: the [Unreal page](../../start-a-game/references/engines/unreal.md). The price: once the video is made, a new take of a line means filming again.
9. **Record the voice first, then freeze the seconds, and only then record the movement.**
   Why: a movement that was performed to guessed seconds has to be done again when the real voice is there. (a judgement; of this film only the voice is recorded)
   Check: every second of the plan hangs on a word of the recording: lesson 20 of [lessons.md](lessons.md). As long as nothing is recorded or filmed, another take of a line then moves everything after it along by itself. After that it means doing it again: lesson 8.
10. **Look at all finished pieces together, through the lenses of the film and beside the storyboard.**
    Why: each piece had looked right by itself. Together, seen from the planned lenses, one piece hid what lies behind it, and another did not touch the thing on which it stands. (*seen* once, in trial pictures)
    Check: the same views as in lesson 2, with the grey picture, the finished one and the storyboard in one row. One such look says more than pictures of each piece turning by itself.
11. **Measure a picture in the frame that the viewer gets, not in the one that the engine draws.**
    Why: the finished picture is a cut-out of what the engine draws. A patch of light and a hand that lay "just at the edge" of the engine's picture were far outside. (*seen* once, in a trial film)
    Check: draw the frame of the finished film into every trial picture, and give all places as shares of this frame.
12. **Test the sign of an angle with one drawn line before you use it.**
    Why: a tilt went the wrong way round, and the check had passed it, because it looked only at the size of the angle. (*seen* once)
    Check: take one line whose place you know, such as the top of a wall. Does it move to the side that you expect? The check compares places, not sizes.
13. **When a still picture has been accepted, let the camera of the film show the same things at its edges. Do not copy its angle.**
    Why: the still and the film did not have the same frame, so the same angle showed something else. (*seen* once, in a trial film)
    Check: list what lies just inside and just outside each edge of the accepted picture, and work out the same list for the new camera.
14. **Before you film a set that stands apart from the level, hide the sky of the level and the signs of the game.**
    Why: a set stood outside the dome that carries the sky. The rim of the dome ran through the picture as a hard curve, and a warning of the engine stood beside it. With the parts of the dome hidden both were gone. (*seen* once each, in trial films)
    Check: one trial picture in every direction in which the film looks. Hide such parts by their tags and only while you film. Switch the words and bars of the game off too. In Unreal the command `showhud` does it for what the HUD class draws, and a second call brings it all back. Widgets need a switch of their own.
