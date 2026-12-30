# Lessons: a camera that jumps while playing

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

Where this camera stands: lessons 7, 8, 13, 22 and 23 of [lessons.md](lessons.md). Films, talks and close-ups: [film-camera.md](../../write-game-scenes/references/film-camera.md).

1. **Rebuild a jump that repeats exactly, outside the engine, before you change a rule.**
   Why: two jumps came at the same place in every run. They were rebuilt with the game's real solid shapes and its own camera rules, and the rebuilt camera lay within half a centimetre of the one in the log. So both causes were proven before anything was changed. (*measured* once each)
   Check: the places of the rebuilt camera stand beside those of the log, picture by picture. Only when they agree, try a cure there, and then in the game.
2. **When the way is known, look along all of it, not a short time ahead.**
   Why: a climb over a wall always runs the same way. The camera looked only 0.2 s ahead and met the top of the wall too late. (*measured* once, in the rebuild; the repair has not been seen in the game yet)
   Check: when such a movement begins, measure the room at its end and bring the camera in evenly over the whole time. Looking ahead by a fixed time is for ways that nobody knows: lesson 13 of [lessons.md](lessons.md).
3. **When the camera begins to turn round something else, let the point it turns round travel there, and test the way back too.**
   Why: somebody got into a car, and the point moved 1.5 m, from the door to the middle of the car, within a few pictures: the camera jumped 61 cm. Getting out had been smoothed long ago, getting in never. With the same 0.8 s for both it is 20 cm. (*measured* once, in the rebuild; not seen in the game yet)
   Check: getting in and out, taking and letting go, aiming and lowering: the largest step of the camera in one picture, for each way there and each way back.
4. **Look at the pictures before and after a reported jump, and ask whether a player can get there at all.**
   Why: a log named one step of 60 cm. It was one of four in a row, 2.4 m in a sixth of a second. Another jump, of 72 cm, was no fault of the game. The robot had started that step in open view, while the room was still being set up; a player meets it behind black. (*measured* once each)
   Check: beside the single step print the way of the camera over the next quarter of a second. Then play into that step from the one before it: a jump that is gone belonged to the start of the test.
5. **At the end of a film, cut back to the player when the view would have to turn more than about 90 degrees.**
   Why: a film without a cut at its end let the camera glide back. It showed the empty seat, because the hero had been moved to the next place already, with a title over it, and then a smear. (*seen* once; 90 degrees is our own choice)
   Check: look at how each film ends and at the first pictures of play: nobody has left their place while the camera still shows it. What else has to be as before stands in lesson 5 of [write-game-scenes](../../write-game-scenes/references/lessons.md).
