# Lessons: work that takes time, and beginning again

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

What the player does with the hands for minutes, and where they stand after a mistake. Signs while the work is done: lesson 25 of [lessons.md](lessons.md). Hiding: [hiding.md](hiding.md).

1. **Do not let the last tenth of a long task fade away. Let the game lead the player through it.**
   Why: at the end of a long task many tiny parts were left. Looking for them is dull. When the game finished them by itself, a reviewer saw a large part vanish that nobody had touched. (*seen* once) Now the game leads the hero to what is left, for 4 s at most, and the hands do real work there. (*simulated* in 640 random cases) In the first film the hero worked for 2 s beside the spot, because the reach of the tool was wrong (lesson 9 of [replays.md](../../measure-first/references/replays.md)), and then four spots went at the same moment, which looks like a fault. In the second film the first spot was met, and the next, larger one was not. (*seen* once each) In the third film the large one was met too, the rest went one after the other, and nothing was left after 4.0 s. (*measured* once, in a film; no player has tried it)
   Check: a clock that is running stands still while the game leads, and the task counts as open until the last movement. The sign for the next task comes after it, not in the middle. What the game takes away by itself goes one after the other, never all at once.
2. **Test two lines: the one along which the player aims, and the one that the thing really takes.**
   Why: the line from the head to the target was free. But the thing starts beside the shoulder, and from there a table stood in between. (*simulated* once)
   Check: both have to be free. Take the second starting point out of the code that makes the shot, the throw or the jet. The line of the player begins at the camera: lesson 2 of [what-robots-miss.md](../../robot-playtest/references/what-robots-miss.md).
3. **When all who ask a question need the same exception, put it into the question.**
   Why: goal, sign and reward each asked whether the work was done. One line in the function that they all ask put the three into the right order. (*simulated* once)
   Check: first read everybody who asks, as in lesson 16 of [split-game-work](../../split-game-work/references/lessons.md): if one of them needs the old answer, the exception gets a question of its own.
4. **Let a player who was caught begin again behind the last cover that they used unseen.**
   Why: every mistake in one part of a level cost the whole way from its start, about 80 s. (*measured* once, in a film of a robot run) With this rule the robot was back at the same obstacle after 32 s instead of 78. (*measured* once, in a film; nobody has played it yet)
   Check: leave out any cover that a guard passes closely, or the player is caught again at once. The cover counts only when nobody is searching for the player. What the restart has to give back: lesson 11 of [write-game-scenes](../../write-game-scenes/references/lessons.md).
5. **Let the two leaves of a door answer as one door.**
   Why: each leaf had a prompt of its own. After the first press the prompt came again for the second leaf, and the second press led the hero past the opening, with the camera in the face. (*seen* once) Now one press opens both. In the next film both were open, and the camera stayed behind the hero. (*seen* once; no player has tried it)
   Check: list everything in the level that is one thing for a person and two for the code: doors, gates, a pair of curtains, a drawer with two handles. One label, one press. It was first taken for a fault of the test robot: lesson 4 of [what-robots-miss.md](../../robot-playtest/references/what-robots-miss.md).
6. **Let a rescue that puts somebody elsewhere ask whether the player is looking.**
   Why: "give up after 5 seconds" set a person down somewhere else in full view. (*seen* once) Now the person tries again every 1.5 s and is moved only when the door between them and the player is shut. In the next film it looked right. (*seen* once)
   Check: for every "after so many seconds" that moves or removes somebody, write down what the player sees at that moment. In a test the rescue counts as a failure: lesson 10 of [what-robots-miss.md](../../robot-playtest/references/what-robots-miss.md).
