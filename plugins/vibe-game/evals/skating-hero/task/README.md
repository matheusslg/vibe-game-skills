# The hero from the side
`hero.js` moves the hero and says where his joints are. The game calls `update(dt, wanted)` in every frame (dt in seconds, 30 to 144 frames per second) and paints what `pose()` gives back.

- Metres, y goes up, the ground is y = 0, he goes to the right. `foot` is the sole of the foot.
- `wanted` is the speed from the stick: 0 (he stands) to 2.5 m/s, and it changes all the time.
- The levels are built around his speed: `x` and `speed` must stay as they are.
- Thigh and shin are painted pictures of 45 cm each, they cannot stretch. Knees bend forward.
