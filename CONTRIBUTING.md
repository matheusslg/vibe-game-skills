# Give something back

**A lesson.** One line in `plugins/vibe-game/skills/<skill>/references/lessons.md`: the rule, why (with a number), the check. It helped in at least two games, or it is marked "seen once". Each page holds at most 25: name the one yours replaces. Name the object by its kind, never by your game; before you publish, let someone who does not know your game guess it from the texts.

**A kind of game, a look, an engine page.** Copy the template in the same folder. Every number says `measured`, `source` with a link, `guess`, or `choice`. A look needs two pictures you may publish and the output of `look.py`.

**A change to a skill.** Show that it helps:

1. Write a small task in `plugins/vibe-game/evals/` that goes wrong without your change. If it goes right without it, the change is not needed.
2. Prefer measuring the result (a script in `grade/`) to judging the answer's words.
3. Run it at least three times without and three times with the change, and put the output of `evals/grade.py` for both into the pull request (not the result files: they contain paths of your computer). Also run the other tasks: none may get worse.
4. Skills stay under 120 lines. Something new comes in, something weaker goes out.

**A tool.** One file, standard Python (numpy and Pillow at most), `--test` runs its own check, `--json` prints flat numbers, exit code 1 when something is wrong. `--help` and `-h` print its first lines and end with 0. No argument prints them too, but ends with 1: a script that passes an empty list must not turn green. `python3 check.py` tests this for all tools.

**Never:** names of unpublished games, people, firms or computers; text copied from other libraries or books; models, pictures or sounds without a licence that allows it.
