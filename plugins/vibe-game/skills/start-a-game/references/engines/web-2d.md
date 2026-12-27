# 2D in the browser and as a desktop app: traps with a check

From work in the browser and in a desktop shell. Seen once each unless a number says more.

- **One file for all.** The same page runs in the browser and in a desktop shell, so every test runs in a browser without a window. Check: the test starts the same file that is shipped.
- **Fixed time step.** Count game time in steps, not in drawn frames. Check: the same input script gives the same end position at 30, 60 and 144 pictures per second.
- **Test the rules without a screen.** Keep rules and numbers apart from drawing. One test plays 300 whole games with a sensible player and fails when the win rate leaves its band.
- **Tap targets and text.** On a phone nothing to press under 44 px; pixel fonts only at whole multiples of their size.
- **Pixel art:** one grid, whole multiples only, no turned or half-scaled sprites beside unscaled ones. Check: count the distinct pixel sizes in a screenshot; there should be one for the world and one for the text.
- **Sound starts only after the first click.** Check: first click on every possible first button.
- **Saving:** "New game" asks before it erases; tests use their own save; an old save still loads after an update. Check: keep one save of each released version and load them all.
- **The shell a player expects from the first day:** title, new game, saved games, settings for picture, sound, game and keys, credits.
