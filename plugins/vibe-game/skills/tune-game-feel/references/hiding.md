# Lessons: hiding, cover and guards

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

How guards search, how hard they are and how long the player waits: lessons 11, 12, 18 and 23 of [lessons.md](lessons.md), and 18, 22 and 23 of [start-a-game](../../start-a-game/references/lessons.md).

1. **Give the model of a hiding place the heights of the running game, and let it repeat two real tries before you trust it.**
   Why: a place behind a hedge was calculated as safe, and in the game the guard saw the player there from 3.0 m. Two things in the model were wrong. The head of the crouching player was at 1.00 m instead of 1.12, and the guard walked a straight line, while the engine leads a guard round the corner of the hedge. (*measured* once, with a robot)
   Check: read the heights out of the log of the game (place of the body minus the ground), and the place of the guard from distance and angle in the line that says "sees". Then replay one real try that failed and one that worked: the model gives both results.
2. **Make the nearest cover real cover, and work out its height from the guard who passes closest.**
   Why: the nearest cover is where a player goes first. (a judgement) A hedge of 1.20 m did not hide a crouching player from a standing guard who passed within about 4 m and looked over it. By calculation 1.30 m is enough, and from 1.35 m on the player hardly sees the guard any more. More is not better everywhere: with 10 cm more on all three hedges, a player who ignores the warning was never noticed. (*simulated*, with our own heights: camera of the crouching player at 1.30 m)
   Check: one row for each cover: closest guard, lowest height that hides, greatest height over which the player still sees. Then the careless player of lesson 12 in [lessons.md](lessons.md) runs again and is still noticed.
3. **Look at every piece of cover through the player's own camera while they crouch behind it.**
   Why: a hedge was a solid core with leaves round it. From the side it was closed. From behind and above, where the camera is, the core was a flat dark box without a lid. Others had black gaps at the edges and holes in the top, so one doubts whether one is hidden at all. (*seen* once each)
   Check: one picture for each hiding place, from the crouching camera, at normal brightness: the cover looks closed, and the player finds their own figure. A matt lid in the colour of the leaves and a row of bushes along the middle closed ours in the test picture (not seen in the game yet); neither stops a body, so hiding and walking stay as tested. Before you add a lamp there, look at what the picture shows: half a lux changed nothing that we could measure, because only the top of the head was in it.
4. **Show a warning mark only for somebody who has a free line to the player.**
   Why: marks for guards whom the player could not see hung over trees and empty places and sent the eyes to the wrong spot. (*seen* once; that they belonged to the other guards is likely, not proven)
   Check: the mark asks the same free line as the eyes of the guard. In a picture of an alarm every mark stands over somebody one can see. For the others a sign at the edge of the screen, or none (our suggestion, not tried).
5. **Let the first picture of a way past a guard show four things: the exit, the cover, the guard, and where the guard looks.**
   Why: one place felt unfair, because the guard stood over the player before any mark appeared. In a later run a reviewer found it readable without a hint: the exit was lit and in view from the first step, the cover lay beside the straight way, the guard stood dark before a lit wall, and a cone of light showed where the guard looked. (*seen* once, in pictures; not tested with players)
   Check: give somebody that one picture and let them point at all four.
