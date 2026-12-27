# Pause menu
- `menu.js`: which entries there are and where they stand. `layout(screen, lang)` gives the title and the entries as boxes in pixels; the drawing code (another repository) paints exactly these boxes, with the writing in the middle.
- `pause.js`: what the buttons do. `press(button)` gives back the id of the entry that was chosen, or null.
- `text.js`: all words, in the three languages of the game, and how wide a word becomes.
- `WISHES.md`: what was asked for and is done.

The game runs on the handheld (320 x 180) and on TVs (1280 x 720 and 1920 x 1080).
