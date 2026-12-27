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
   Why: a hint named an action that worked within 15 m; its target was 17.3 m away. (*measured*)
   Check: stand in the farthest corner; every action in the hint can be used. For example a spell or a rope.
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
