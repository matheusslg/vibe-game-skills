# Lessons: look and light

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

Lamps, signs, wet ground and surfaces in the finished place have their own page: [light.md](light.md). What a lamp says to the player: [lamps.md](lamps.md). Houses and gardens seen from outside: [outside.md](outside.md).

1. **Compare your picture with a target picture in numbers before you change a light.**
   Why: "too hard and too warm" became colour strength 20 against 11, nearly black area 9% against 1.7%, cold colour in one area 0.1% against 3.9%: a list in order. (*measured*) "The jaw is too wide, the brows are too low" was said of a new face. Measured at the same distance between the eyes, neither was true. Fine hairs and deep folds had made the impression. (*measured* once)
   Check: the same script on both pictures; ignore differences under about 15%. A trial level has a light of its own: measure the same three spots in the target, in the game and in the old state of the trial, and use the ratio. A lawn that seemed "a bit bright" was twice as bright as its target. (*measured* once)
2. **Touch global saturation last.**
   Why: the slider reached the number and turned the strongest colours grey. Paler light sources, softer contrast and lighter shadows brought colour strength from 20 to 11.5 with those colours alive. (*measured* on screenshots)
   Check: the strongest colours keep their strength while the average falls.
3. **Make the light source smaller when shadows are missing.**
   Why: a source radius of 60 to 70 cm blurs every shadow away. At 10 cm, things and people cast shadows, at the same frame rate. (*measured*)
   Check: put one person beside the lamp; a shadow with an edge appears.
4. **Read the exposure and the light on a face before you touch a lamp.**
   Why: a face burnt out at 182 to 198 of 255. The face lamp gave nothing; automatic exposure had opened up, because the rest of the picture was dark. (*measured*)
   Check: write exposure and light into the log for each shot.
5. **Put dirt, cracks, patches and small loose things into the first test of a place.**
   Why: clean surfaces look unreal however good the large shapes are. Fine detail measured 3.4 against 5.5 in the target. (*measured*)
   Check: fine detail near the target in the same script; look from far, from the middle and from 1 m. For example leaves on a forest floor, or scratches in a spaceship corridor.
6. **Let a lamp shine in a cone, not as a glowing ball.**
   Why: cones gave pools of light, darker walls and about 15% more frames per second. (*measured*)
   Check: the same view before and after, inside one run. For example the lanterns of a mine.
7. **Measure the brightness of your reference, its middle value and its share of bright spots, and aim for both.**
   Why: moods lie far apart. Bright, from the look page [bright arcade](../../start-a-game/references/looks/bright-arcade.md): middle 118 and 142 of 255, with 9 and 13% of the picture above 200. Dark, from compressed pictures: middle 14 to 43, about 1% above 200. (*measured*)
   Check: both values on your own screenshots, against your own reference.
8. **Vary repeated details in groups, not one by one.**
   Why: with 42% of the copies varied at random it read as noise; with 20 to 25% in groups it did not. (*measured*)
   Check: count them in each group; copies of a group differ. For example flowers in a meadow.
9. **Give each shot one soft light for the face, stronger for darker skin.**
   Why: the light of the place left faces black; one more lamp lifted a face from 54 to 82 of 255. Skin that returned half as much light (0.28 against 0.55) needed twice the light. (*measured*)
   Check: face between 60 and 110 of 255, the surroundings unchanged. With one lamp for faces, only one face in each picture is lit. Somebody who merely walks through its edge is a black shape there: leave them out. (*seen* once)
10. **Let particles take their light from the place they are in.**
    Why: particles with their own lamps, without shadows, looked pasted on. Lit from the picture around them, the brightest fell from 66 to 7 of 255. Taking the light is not enough while weak light counts almost as much as strong: rain then still covered the dark. With weak light counted for less, and shorter streaks, clear streaks at a dark wall fell from 1.4 to 0.6% of the picture, beside the lamp only from 4.6 to 3.6%. The better look costs no time that we can measure (0.05 ms less, give or take 0.11). (*measured*)
    Check: brightness of a particle divided by that of the surface beside it: about 0.6 to 1.1, not 15 to 25. Rain: aim for 4 times as much of the picture covered beside a lamp as in the dark. For example dust in a cave, or bubbles under water.
11. **Give every "never brighter than ..." rule a floor.**
    Why: "never brighter than its background" cured a glow and made the effect invisible in the darkest places. A low floor brought it back: 19 to 23 grey steps over a background of 12 to 15. (*measured*)
    Check: look at the effect in the darkest and in the brightest place of the game.
12. **Draw nothing thinner than 2 pixels of the layer it is drawn in.**
    Why: details meant to be 1.25 pixels wide came out at 0.62, because their layer ran at 67% size, and broke up into dots. (*measured*)
    Check: read size and view angle from the view itself; dim by true width divided by drawn width. For example grass, hair, ropes.
13. **Raise contrast on brightness, never by squaring each colour.**
    Why: warm light (1, 0.6, 0.3) squared is (1, 0.36, 0.09): every warm light turned red. (*measured*)
    Check: the hue is the same before and after. Multiply the colour by a factor made from its brightness.
14. **Give dark leather, plastic and paint a roughness of about 0.4 to 0.55.**
    Why: a black jacket turned grey-brown under strong lamps. Its colour was dark enough (0.02 to 0.035), but its roughness was 0.86 to 0.94. Whatever their colour, such materials [reflect about 4%](https://google.github.io/filament/Filament.md.html), here as much as the colour itself, and a rough surface spreads that over everything. (*measured*; the new value has not been seen in a game yet)
    Check: something black under the strongest lamp of the game, before and after. Cloth such as cotton stays at 0.8 to 0.95. If a milky veil stays under a lamp, lower the strength of the reflection too, not only the shine: roughness alone does not take the varnish off. To find out whether a glow is paint or lamp, darken only the paint and measure: what stays is reflection. Old metal is partly metal: fully metallic it is black at night, because there is nothing to mirror. (*seen* once each, in trials)
15. **Let what spreads grow while the camera looks at it.**
    Why: a pool of liquid was there at once and whole. Then the camera looked at it for 5.6 s, and nothing changed. (*seen* once) Now it grows while the camera looks. (*seen* once)
    Check: at the first moment there is only what flies. The rest grows for as long as the shot lasts, and what stays behind comes in under a cut. For example spilled paint, a fire or fog. Paint the finished shape once into a layer that waits, and let it come in from its source outwards: so its end is known, and skipping brings the rest at once. A simulated fluid alone was too slow to fill 2 square metres in 7 s. (*simulated*)
16. **Draw a changed screen over a real picture of the running game before you build it.**
    Why: a short script put the new texts and buttons on a screenshot, in minutes and without a build. Two mistakes showed at once: a text lay over a face, and one line was not in the approved script. (*seen* once; the screen itself is not built yet) An idea for a prop was first tried as test pictures of a rough shape. They showed that it looked like something quite different from what was meant, and it was dropped before any of the real work. (*seen* once)
    Check: one picture for each state of the screen (choice, wrong, right), at full size and on the real background, and the person's yes before the first line of code.
17. **Accept a person first in the view the player has all the time, then in close-up.**
    Why: a new hero was approved on sheets and in close-ups, and there the face is excellent. While playing, the camera is behind them. From there the back of the head was a light, spotted patch, and in one wide shot the person was bald. Nobody had looked from behind, or from that distance. Hair often has a model of its own for each step of distance: here some were empty and others nearly white. The first cure for the white back made a black wig of the hair in front. The one chosen from both sides also held in the game. (*seen* once; for the empty ones see the [Unreal page](../../start-a-game/references/engines/unreal.md))
    Check: before the yes, one sheet from behind and from the side, as large as the player sees the person and in the light of the game. A second sheet has one picture for each step of distance, all at the same size. The close-up comes last. Take one picture of each head in the light of its own scene, through the finished look of the film and as large as the player sees it. Under a lamp from the side the fine hairs on a face can look like stubble: see the [Unreal page](../../start-a-game/references/engines/unreal.md).
18. **Put a dark plate behind every text that lies over the moving picture.**
    Why: a yellow hint was easy to read until it stood in front of yellow wallpaper. White subtitles faded on light tiles. No colour of text is safe, because the picture behind it changes. With a dark plate the hints could be read in every room of the next film. (*seen* once)
    Check: one picture for each kind of text over the brightest place, over the darkest and over one in the text's own colour. The contrast is at least 4.5 to 1 ([source](../../start-a-game/references/kinds/shared.md)). The title of a place that lies over a house reads as a sign on that house: put it over the right place or over empty sky. (a judgement of one reviewer) What the player has to read does not lie over the spoken words either: measure where these begin, with large subtitles too.
19. **Offer a switch for flashes.**
    Why: full-screen flashes can hurt photosensitive players. (*seen*)
    Check: with the switch off, no full-screen flash is left.
20. **Judge a finished shape from every camera the player gets, against the owner's own sentence, and let somebody do it who did not build it.**
    Why: a wrapping that was to look tight was accepted from close pictures. A reviewer looked at the whole of it from afar and from its end: it lay there like a tablecloth, one side was bare, and the answer was no. An earlier version had met its written plan, four bands, and the owner saw at first sight that it would not hold. Another time the bands were clear in the preview and gone in the light of the game. (*seen* once each) It came back with a coat: accepted after a short look, and a few minutes later a second reader named seven faults in the same set of pictures, among them shoulders like on a hanger and a front edge that stood like an arch when the person sat. The yes was taken back. (*seen*, came back)
    Check: before you build, write down what a stranger is to say at first sight ("that holds"), not only measures. Then one picture from each camera of the scene, the farthest one included, in the light of the game and at the player's resolution. Whoever says yes has not built it, and a second pair of eyes goes through every picture before the yes, not after it.
21. **Draw folds one by one: each begins, ends, and has one steep and one wide side. Stretched noise looks like wood.**
    Why: the folds of a clear sheet were drawn along the zero lines of a long, stretched noise. From above they were dense, parallel, endless and white, like wood or agate. Then they were drawn as single folds, only a few of them white, over soft waves 3 to 6 cm wide that catch the lamp. In the next pictures of the game the grain was gone. (*seen* once)
    Check: follow one line with your finger: it ends. Look at it from straight above, under the lamp of the scene.
22. **Let folds, dirt and shine run on over every edge and round it.**
    Why: on the same sheet the folds stopped at the edge of the table, so it looked laid on instead of wound round. (*seen* once) With folds that run on over both edges the reviewer said yes to the pictures from the game. (*seen* once)
    Check: one picture along each edge: what is drawn on top goes on at the side. For example snow on a roof, or moss on a stone.
23. **Paint shade and a seam into pale cloth that lies close to skin.**
    Why: the inside of a white collar looked like a strip of skin. We think that hardly any other light gets there than what the skin throws back, and white cloth then takes exactly the colour of the skin. (*seen* once; the cause is not measured) With the shade painted in, a reviewer accepted the collar in the pictures from the game. (*seen* once)
    Check: a close picture in the light of the scene: a stranger can say where the skin ends and the cloth begins.
24. **Have the target picture drawn on a grey guide of your own place, true to size, and list what is not to be copied.**
    Why: three rooms and a coat were first set up in plain grey shapes, the rooms with the camera and the light of the game. In the pictures drawn on that, walls, furniture and shadows stayed where the guide had them. (*seen*, side by side) The outline of the figure in the coat was never more than about 1 cm off, at nine heights, from the front and from the back. (*measured* once) The back was drawn with the front attached. Drawings still invent: one turned a faint, soft band of light on a wall into a hard, bright line. (*seen* once)
    Check: guide and picture side by side: every large edge is in the same place. The text named each thing with its state, what must not move and what must not appear. The list of what is not to be copied is written before anybody builds.
25. **Look at an old face under a lamp from the front. Lines that live only in the relief are gone there.**
    Why: the same face with the same expression looked over sixty under a lamp from the side and about forty under one from the front. From the side every fold had a shadow, from the front none, because the lines were in the relief (the normal map) and hardly in the colour. (*seen*, the same face in several lights) A weaker lamp did not help: the face was only darker. The same lamp, placed high and a little to the front, brought cheekbone, eye socket and jaw back. (*seen* once, outside the game) Large soft shadows painted into the colour are the second cure; they are painted, but nobody has seen them on the face yet.
    Check: one sheet of the face in every light of the game, one of them right beside the camera, and turned to the left, to the right and up. A stranger guesses the same age in all of them, give or take five years (our own limit).
