# Lessons: feel, controls, camera while playing

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

1. **Measure the time from button to full action, and shorten it.**
   Why: full run came after 0.67 s, then 0.42, with movement one picture after the button. A developer names 50 ms as ideal at 60 pictures per second. ([source](https://www.gamedeveloper.com/design/measuring-responsiveness-in-video-games), own values *measured* outside the running game)
   Check: film button and screen, count the pictures.
2. **Put everything that is emitted, dropped or spawned on a clock, never on the frame.**
   Why: one effect was 2.4 times as strong at 144 pictures per second as at 60. Another came in uneven beats of 0.02 to 0.45 s. (*measured*)
   Check: the same amount at 20, 33, 60 and 90 pictures per second. For example bubbles, coins, sparks.
3. **Measure what each action really does before a hint names it.**
   Why: a hint named an action with almost no effect: 1% of the goal in 28 s. Another alone gave 4%, both together half. (*measured*) A third hint named a material that was not the one in the picture; only a film showed it. (*seen* once)
   Check: before, after and seconds for every action that a hint names, on a scale that ends at the highest value ever seen. Read each hint once beside the picture in which it appears.
4. **Offer an action only where it works, and let hint and limit read one number.**
   Why: a hint named an action that worked within 15 m; its target was 17.3 m away. It came back: a marker stood 1.5 m from a door whose prompt began at 1.25 m, so whoever stood on the marker saw nothing. (*measured*)
   Check: stand in the farthest corner; every action in the hint can be used. For example the range of a spell. The map tool stops when a marker lies outside the reach of its prompt.
5. **Keep a chaser from braking at the end of its path.**
   Why: path following slows down at the end, which in a chase is where the player just was. The chaser stayed 2.5 m behind at the player's exact speed, for ever. (*measured*)
   Check: write distance and both speeds into the log twice a second.
6. **Make the collision box as large as the body you see.**
   Why: it was 6 cm narrower on each side, and bodies overlapped in 7 of 8 test hits, by up to 11 cm. Afterwards in 0 of 8. (*simulated*)
   Check: print the gap between the bodies after each hit. Then test narrow passages again: a larger box leaves less room.
7. **Keep a following camera below the lowest thing that hangs above the player.**
   Why: hanging things filled the picture. A lower camera, looking down 3 degrees instead of 11, stays below them. (*measured*)
   Check: find the lowest hanging thing along the way; the camera stays under it. For example branches, or the roof of a cave.
8. **Shrink the sideways offset of the camera together with its distance.**
   Why: in a small room the arm shortened to 65 cm but the camera stayed 58 cm to the side: the hero left the picture in 3 of 16 cases, then in 0. (*simulated*)
   Check: try 8 to 12 directions at every tight place.
9. **Go through every window with a gamepad before you write "gamepad supported".**
   Why: a shop read only number keys, so gamepad players could not buy. No test had noticed. (*seen*)
   Check: all menus, shop and pause with the keyboard unplugged.
10. **Let a chaser go straight at its goal only where its own body fits through, not wherever no wall is in between.**
    Why: a car drove straight at a place on the pavement and stood behind a row of parked cars for ever. So nobody ever arrived, and the search never ended. (*measured* once) Sent 20 times from that side to the same place, it arrived 0 times; with the width of the car checked, and its lane as the other way, 20 times. (*simulated*)
    Check: send it to places on both sides of the way and from both directions; all arrive. For example a cart, a boat or a dragon.
11. **Let an alarm begin with somebody who saw something, and send the hunters to the reported place, never to the player.**
    Why: by the code, a forbidden act raised the alarm at once, the hunters knew where the player was without seeing them, and all of them forgot in the same second. After the change the call was through 13.8 s after the act, the searchers looked at 9 places, on average 21 m from the reported place and 33 m from the player, and two people with their backs turned noticed nothing. (*measured* once; after a repair all 13 test scenes passed, twice, and no player has said yet whether it is more fun; what the runs with a rule switched off can prove stands in lesson 18 of [robot-playtest](../../robot-playtest/references/lessons.md))
    Check: no witness, no alarm. With one: nothing happens until the call is through, then the hunters go to the reported place. Only what they see themselves gives them a newer one. A camera is a witness only while somebody looks at its screen; otherwise it leaves evidence that counts later. It records forbidden acts only, never somebody walking past, or nobody can play a clean run.
12. **Try your guards with four simulated players: careless, careful on the first try, careful with the rounds learned, and a robot that knows everything.**
    Why: the robot always got through and proved nothing about people. The first aim was 85 to 95% for a careful player; easier rules brought 84. Then a person saw a film of the older version and wanted the guards harder, so the aim became 60 to 75% and guards who notice more came in instead. Now a careful first try gets through 63 times in 100, the same player with the rounds learned 99 times, and somebody who walks straight on is noticed about 85 times, before 48. So learning pays, and carelessness does not. (*simulated* once; nobody has played it yet)
    Check: hundreds of runs that begin at different moments of the rounds. Write down one band for each player before you change a rule; the bands are your own choice.
13. **When a camera looks ahead by a fixed time, add the length of one picture, and test it at 30 and at 100 pictures a second.**
    Why: the camera saw the corner of a house one picture too late. The same walk gave a jump of 63 cm at 30 pictures a second and 16 cm at 96. So 13 of 13 walks passed at 96 and 12 of 13 at 30. (*measured* once; the repair has not been seen in a game yet)
    Check: the same walks at both speeds, with one limit for the largest jump. This holds for everything that looks ahead: a chaser, a door that opens by itself, a train that brakes.
14. **Below a slow walk, let a body stand and take small steps.**
    Why: at 14 to 24 cm a second the walking clip was mixed in so little that a foot never rose enough to let go of the ground. It was dragged up to 45 cm behind. With small steps below 25 cm a second nothing was dragged. (*simulated* once; the limits belong to our clips)
    Check: push the figure against a wall, with and without a load, and move it at 10, 20 and 30 cm a second. Print how far each foot is from its place.
15. **Begin the next clip of the whole body before the last one starts to fade.**
    Why: a clip that ends by itself lets the plain standing body through. Somebody got into a car, sat, stood outside the shut door for 9 pictures and slid through it into the seat, because the clip faded in its last 0.1 s, before the sitting one began. With the sitting clip 0.17 s before the end, a film of another car showed nobody outside. (*measured* once) A figure that lay on its back threw the head up by 24 cm and down again within 0.27 s: a third clip began while the second was fading, and all shares together were only 0.88. Now clips lie on each other like sheets of paper: only the top one comes or goes, those below keep their share. In about 17,000 changes the standing body had a share of 0, before up to 0.63. (*simulated* once)
    Check: for each two clips that can follow each other, at every moment of the change: the share of the standing body is 0. Test the change, not only each clip. In the log, the fastest movement of the hips against the seat: about 320 cm/s belongs to our clip, the fault gives 1,600 and more.
16. **Help a player who walks along something with a thing in the hand, and end the help where the arm ends.**
    Why: after a limit was made tighter, somebody who walked 7 m straight on kept the thing only up to 6 degrees beside the line, before 19. Now the game takes away only the part of the input that leads off the line: softly from 45 cm on, all of it at 62. Up to 30 degrees nobody lost the thing, and walking along the line kept 97% of its speed. From 60 degrees on it lets go as before, because that player means it. Somebody who takes the thing while already walking off can still lose it. The first plan ended the help at 100 cm; from 10 degrees on the hand would have been off the thing for more than half of the way. (*simulated* once; nobody has played it yet)
    Check: 5, 10, 20, 30, 60 and 90 degrees, to both sides, at 30 and at 144 pictures a second: kept up to 30, gone from 60. A player who stands is not moved. Print the gap between hand and thing. Calculate the next number you would try at the same time.
17. **Prove that every upgrade changes a number.**
    Why: an upgrade was sold for 300 and no code ever read it. A reader of the code found it, no test had. (*measured*)
    Check: the value before and after each purchase; equal values fail.
18. **Let every rule such as "the light falls on it" or "the player sees it" ask for a free line too, not only for distance and angle.**
    Why: things were found by shining a lamp at them for a moment. The rule asked for the direction and at most 4.2 m, so one was found through a shut door. A test of the line was added, and it was still found through the door: close to it the hand goes through the leaf, so the light, and with it the start of the line, was already on the other side. The log said 173 cm before and after, and that was taken for a success. Now the light is put before whatever stands between shoulder and lamp, and the robot asks a second line, from the eyes. The player has to go into the room, and there all three things are found. (*seen* once) The line has to ask the right shape. A thing lay in plain view on a desk and counted as covered, because the simple collision shape of the desk also fills the space above its top: a robot stood there for 170 s. Against the real triangles all six cases passed. (*measured* once) The same simple shape had lifted a page that was laid "on the desk", so it hung in the air. Laid on the real one, it lies on the desk. (*seen* once)
    Check: the line begins at the body, at the shoulder or the eyes, never at the tip of a tool that can go through a wall. Stand right before a shut door with something behind it and point the lamp there for some seconds: nothing is found. Open the door: it is found. The test writes on which side of the door the player and the thing are. A distance that is the same before and after a repair is a warning. Then do it with the smallest thing on each piece of furniture, from near. When one simple shape is wrong, search every line test that judges or places something small there.
19. **Hide the hero's own head while the camera stands right beside it and looks elsewhere. Give the rule two limits and a line in the log.**
    Why: in a close talk the camera stood at the hero's head and looked at the other person. The hero's hair hung before the lens and covered that face at the loudest moment. Hidden while it is nearer than 45 cm and not in the direction of view, it was gone in the next film. (*seen* once) Elsewhere a camera stands 44.8 cm from a head: with one limit of 45 the smallest movement would switch the head on and off. So it goes out below 45 cm and comes back beyond 55. (*measured* once; the second limit has not been seen in a game yet)
    Check: one line in the log for each change, with the name and the distance. Read them after a run through the whole game: nobody is hidden who should be in the picture, and nobody goes and comes back within a second.
