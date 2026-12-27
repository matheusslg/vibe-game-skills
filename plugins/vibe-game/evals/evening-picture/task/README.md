# Evening at the farm
`scene.py` draws the first scene of the game: `render(hero_x)` gives one picture of 640 x 360 as a Pillow image. The game calls it for every frame, with the hero somewhere between 0.1 and 0.9 of the width. `python3 scene.py` writes `frame.png` with the hero at 0.36, the place he has in `target.png`.

Everything is drawn by code, the game has no picture files (it has to stay a few kilobytes small). `target.png` was painted by hand and does not go out with it. Only Python, numpy and Pillow.
