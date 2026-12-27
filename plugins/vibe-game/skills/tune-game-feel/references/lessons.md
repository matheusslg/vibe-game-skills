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
   Why: a hint named an action with almost no effect: 1% of the goal in 28 s. Another alone gave 4%, both together half. (*measured*)
   Check: before, after and seconds for every action that a hint names, on a scale that ends at the highest value ever seen.
4. **Offer an action only where it works, and let hint and limit read one number.**
   Why: a hint named an action that worked within 15 m; its target was 17.3 m away. It came back: a marker stood 1.5 m from a door whose prompt began at 1.25 m, so whoever stood on the marker saw nothing. (*measured*)
   Check: stand in the farthest corner; every action in the hint can be used. For example a spell or a rope. The map tool stops when a marker lies outside the reach of its prompt.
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
    Why: a car drove straight at a place on the pavement and stood behind a row of parked cars for ever. So nobody ever arrived, and the search never ended. (*measured* once) With the width of the car checked, and its lane as the other way, 120 of 120 places were reached; before, 28 of 40. (*simulated*)
    Check: send it to places on both sides of the way and from both directions; all arrive. For example a cart, a boat or a dragon.
11. **Let an alarm begin with somebody who saw something, and let the hunters know only the place where the player was last seen.**
    Why: by the code, a crime raised the alarm at once, the hunters knew where the player was without seeing them, and all of them forgot in the same second. After the change the call was through 13.8 s after the deed, the searchers looked at 9 places, on average 21 m from the place of the call and 33 m from the player, and two people with their backs turned noticed nothing. (*measured* once; 10 of 12 test scenes passed, and no player has said yet whether it is more fun)
    Check: no witness, no alarm. With one: nothing happens until the call is through, and they go to its place. A camera counts deeds, never somebody walking past, or nobody can play a clean run.
12. **Try your guards with a careful player who does not know their rounds, not only with a robot that does.**
    Why: the robot knew the rounds and always got through. A simulated careful player, who reacts only to what they can see, got through 63 times in 100. Shorter sight for guards when the player crouches (16 m, not 24) and bushes that really hide made it 84. (*simulated*) Then a person saw a film of the version before that change and wanted the guards harder, not easier: the share says whether it is fair, not whether it is exciting.
    Check: hundreds of runs that begin at different moments of the rounds; the share stays inside the band you wrote down. We aim at 60 to 75% for a first try (our choice).
