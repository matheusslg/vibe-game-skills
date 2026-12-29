# Third-person action and stealth

Lives on: The player always knows who can see them, how close they are to being caught, and how to get away.

Trust: **S** = published in the developer's own code, talk, paper or guideline, or quoted from the developer. **P** = press, report or fan wiki. **G** = our guess, no source. **-** = nothing solid found, so no number is given. "Computed" means worked out here from the published values. Pages read in December 2026. These numbers are places to start, not targets to defend.

| What | Number to start from | How to measure it in a running build | Source | Trust |
|---|---|---|---|---|
| Camera distance behind the character | 2.4 m (Godot's official demo, not a shipped game) | Distance from camera to pivot with no wall behind | [Godot third-person demo, player.tscn](https://github.com/godotengine/tps-demo/blob/master/player/player.tscn) | S |
| Camera pivot height | 1.6 m, camera tilted 20 degrees (tilt computed from the scene file) | Read the pivot height above the feet | [Godot third-person demo, player.tscn](https://github.com/godotengine/tps-demo/blob/master/player/player.tscn) | S |
| Vertical field of view | 75 degrees, the engine default that the demo leaves unchanged | Marker test at the top and bottom edge | [Godot Camera3D reference](https://docs.godotengine.org/en/stable/classes/class_camera3d.html), [Godot third-person demo, player.tscn](https://github.com/godotengine/tps-demo/blob/master/player/player.tscn) | S |
| Camera turn speed on a stick | 3.0 rad/s, 172 degrees/s (computed) | Full stick for 2 s, log the angle | [Godot third-person demo, player_input.gd](https://github.com/godotengine/tps-demo/blob/master/player/player_input.gd) | S |
| Aim button: tap or hold | 0.4 s decides between the two | Press for 0.3 s and 0.5 s and check the mode | [Godot third-person demo, player_input.gd](https://github.com/godotengine/tps-demo/blob/master/player/player_input.gd) | S |
| Time in view before an enemy notices | 1 to 2 s; shorter in combat, longer if the player was never seen | Stand still in view, log first sight to alert | [The Last of Us, human enemy AI chapter](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf) | S |
| How far an enemy sees | 40 m at most; certain within 15 m in full light; recognises within 20 m in combat (The Dark Mod) | Walk toward a guard in 1 m steps, plot detection against distance | [The Dark Mod, SysCvar.cpp](https://github.com/stgatilov/darkmod_src/blob/trunk/game/gamesys/SysCvar.cpp) | S |
| Speed against normal walk | Run 2.12 times, crouch 0.54, creep 0.44 (The Dark Mod) | Time each over the same corridor | [The Dark Mod, SysCvar.cpp](https://github.com/stgatilov/darkmod_src/blob/trunk/game/gamesys/SysCvar.cpp) | S |
| When the enemy loses the player | Moved more than 5 m from the believed spot; one enemy goes to check after 10 s or more unseen | Break line of sight, log distance and time to the search | [The Last of Us, human enemy AI chapter](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf) | S |
| When a guard misses a silent partner | After 10 s of hearing them, then 5 s of silence (Splinter Cell Blacklist) | Remove one of two guards, log when the other reacts | [Splinter Cell Blacklist, perception chapter](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter28_Modeling_Perception_and_Awareness_in_Tom_Clancy%27s_Splinter_Cell_Blacklist.pdf) | S |
| From being seen until enemies start to search, when the player has slipped away | About 30 s; at nearly 2 minutes the enemies seemed not to react | First alert to the first enemy that searches | [The Last of Us, human enemy AI chapter](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf) | S |
| From a forbidden act that a person sees until the alarm | 8 to 15 s, a visible call for help (our choice; 12.3 and 13.8 s measured in two test scenes of our own game) | Let one person see it, log act and alarm; without a witness no alarm may come. A camera is a witness only while somebody looks at its screen | - | G |
| How often a careful player gets past the guards on the first try | 60 to 75% (our aim; 63% in a simulation, not played yet) | Simulated player who does not know the rounds, hundreds of starts | - | G |
| Camera distance and view angle in shipped big-budget games | no source found | Measure a reference game yourself from a capture with a known object size; it worked for us with one picture: lesson 22 in [tune-game-feel](../../../tune-game-feel/references/lessons.md) | no source found | - |

## First grey-box test that proves the fun

Build one room of boxes with two patrolling guards that need 1 to 2 s of sight to react, a 20 m view and a camera 2.4 m back, and show the detection level as a plain bar. It passes when a tester who is caught can say why in 9 of 10 cases, and gets back to hidden by moving more than 5 m out of sight.

The pass marks in this test are our proposals (trust G); the build values come from the table unless marked.

Witnesses, hunters and guards: lessons 10 to 12 in [tune-game-feel](../../../tune-game-feel/references/lessons.md).

## Three most common mistakes

1. Using one simple view cone. Naughty Dog found that it misses players who are close, and made the angle wider as distance shrinks; Ubisoft found that it sees too much to the sides at long range. Source: [The Last of Us, human enemy AI chapter](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf), [Splinter Cell Blacklist, perception chapter](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter28_Modeling_Perception_and_Awareness_in_Tom_Clancy%27s_Splinter_Cell_Blacklist.pdf)
2. Making detection cleverer than the player can predict. A test that weighted many body joints was dropped for one point on the body, because players could not tell when they were hidden. Source: [The Last of Us, human enemy AI chapter](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf)
3. Enemies who keep advancing on a place the player left long ago. The Last of Us sent one of them to look as soon as the player was 5 m away from where they believed him; the time until they searched fell from nearly 2 minutes to about 30 s. Source: [The Last of Us, human enemy AI chapter](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf)

Which mistakes are the *most common* is our judgement; the sources show that each one happened, not how often.
