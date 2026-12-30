# Unreal: traps with a check

Measured with 5.8 and 5.9. Test again in your version; names of settings change.

## Speed and crashes

| what you see | why | check or cure |
|---|---|---|
| Crash on the first frames, not always | async compute with some cards and drivers: 3 of 7 starts, 0 of 44 after `r.RDG.AsyncCompute=0` | count 20 starts before and after |
| Crash after about a minute in the menu | memory is cleaned about every 60 s; a picture in a Slate brush is not held by the engine | leave the menu alone for 3 minutes; hold such pictures with `TStrongObjectPtr` |
| Crash that moves around inside the engine | your own code damaged memory earlier | compare several reports, search for your own function names |
| Two runtime pictures show the same content, then a crash | `UTexture2D::CreateTransient` twice with one name rebuilds the first | leave the name out |
| Stutter in the first seconds of every start | walk map was empty and is built again (4 s at 15 fps) | print the number of built tiles; 0 stops the build |
| Stutter only in hidden or remote windows | nothing paces the game there | judge on a real screen |
| Slow with one far, large light (sun, moon) | shadow sharpness: `r.Shadow.Virtual.ResolutionLodBiasDirectional` from -1.5 to -0.5 gave about 18% | same view, two pictures |
| The graphics card dies with a page fault, and the log names a texture at that address | a texture without a virtual address is listed as if it began at `0x0`, so it seems to hold every low address. Ours named a shadow texture from `0x0` to `0x20000000` (seen once) | do not follow a resource whose range begins at `0x0`. Look first at the active shader and its pass: ours was a ray tracing hit shader in the reflections of Lumen |
| Slow with hardware ray tracing in Lumen | reflections work out light and material at every hit: `r.Lumen.HardwareRayTracing.LightingMode=2`, "hit lighting" | `0` takes them [from the surface cache](https://dev.epicgames.com/documentation/en-us/unreal-engine/API/Runtime/Engine/ELumenRayLightingMode): 55 to 67 pictures a second on a wet street at night, 44 to 60 in a room with two digital humans (5.9, RTX 4070 Ti SUPER, 3440 x 1440, same places, one run each). `r.RayTracing.PersistentSBT 0` changed nothing (55). Mode `0` also leaves out the shader of the row above; that this ends such crashes is not proven. 61 pairs of pictures of the room from the same moments differed by 0.5 to 2% on average, and at most 3.5% of a picture by more than a tenth; by eye only a scratched metal edge was calmer. On the street only three pairs could be compared. Epic calls the surface cache [the lower quality](https://dev.epicgames.com/documentation/unreal-engine/lumen-technical-details-in-unreal-engine) |
| MegaLights seems to do nothing | needs `r.RayTracing=True`, says so only in red text on the screen | switch on before the first big import: all shaders are built again |

## Light and picture

| what you see | why | check or cure |
|---|---|---|
| No shadows although lamps cast them | light source radius of 60 to 70 cm | 10 cm: shadows at once, same speed |
| Guards notice the player in a corner that looks dark | code that reads the bare `Intensity` of a lamp as candela takes a point light set in lumens for 12.6 times (4 pi) too bright (read and calculated) | set lamps in candela, or convert. For a spot light [the factor is another one](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-physical-lighting-units-in-unreal-engine) |
| Dark smudges with one straight edge | old pieces in the shadow cache | `r.Shadow.Virtual.Cache=0` (cost about 5%) |
| Thin details (grass, hair, ropes) break up into dots | thinner than 1 pixel after upscaling | at least 2 pixels of the *render* size, dimmed by true width / drawn width |
| Decals lie on their side | width runs along their Z axis | test with a decal that has writing on it |
| Dashes along seams on Nanite models | texture detail guessed in a custom node | pass `DDX`/`DDY`, sample with gradients |
| Small flat things on a table break up and come back, several times a second | they lie exactly in the table top. `GetComponentsBoundingBox()` leaves out parts without collision, so the height to lift them by was 0 (seen once) | `GetComponentsBoundingBox(true)`; afterwards they were whole in every picture |
| A line test says "covered" for a small thing in plain view on a desk, or puts it in the air above it | it asks the simple collision shape, which can fill the space over the top | `bTraceComplex = true` in `FCollisionQueryParams`, so that it asks the real triangles |
| Blank or grey surfaces in a test picture | materials still loading | judge the second picture, some seconds later |
| A picture in a menu is stretched or beside its place, or a grey checkerboard stands there when it is shown for the first time | the texture is still being made and gives the size of a square stand-in (seen in a game that was not packed; in a packed one not tested) | wait until it is ready before you read its size; load it early, hold it, and log when something is shown that is not ready |
| Dark rooms look far too bright in pictures from a test camera | automatic exposure opens up | fix it at the lowest value the game allows, then compare one dark and one bright place with pictures from the game |
| A lamp or model that you added to the game mode changes nothing, not one step of brightness | the game mode is an `AInfo`: hidden in the game, with everything that hangs on it | give it an actor of its own. A lamp that changes nothing at all is not weak, it is not there |
| `? :` between vectors does not compile | shader language | `select(condition, a, b)` |

## People and movement

| what you see | why | check or cure |
|---|---|---|
| Computer players glide | stock walk needs acceleration, path following has none | `bUseAccelerationForPaths`; measure that feet move when the body does |
| A chaser never catches anybody | path following brakes at the end, which is where the player just was | `SetFixedBrakingDistance(20)` while chasing |
| People stand stiff with arms out | a clip is missing; the log only whispers | fail the round on every "missing" line |
| Clothes that follow a body lose small movements after the skin under them was deleted | the engine works out only the joints that the mesh of the body uses (read in its code, not measured) | keep the skin, cut it into sections and hide the covered ones |
| A second layer over the clothes fits in every test outside the engine, and in the game the sleeves stand in front of it | the body's own animation blueprint moves small twist and muscle joints after the clip, and sleeves hang mostly on these. On a lying MetaHuman it turned the caps of the shoulders by 93 degrees and moved them 8 to 10 cm (measured once, only this body and pose) | do not guess where they end up: three guesses cost more than one run. A switch writes the finished joints of everybody near the camera into the log beside each test picture. Built on these joints, the layer lay over the sleeves in the game (seen once) |
| Rooms nobody can enter | walk map cells too coarse: 19 cm cells closed openings up to 1.10 m | about 5 cm; ask for a whole path from the start to the room. Between two walls 82 cm was still too narrow for a radius of 35 cm with cells of 4.75 cm, 92 cm was enough. A body 60 cm wide fits through both, so a test with a body does not prove that a guard can walk there |
| Somebody walks into a wall that was put up while playing | the walk map is static and saved with the level, so a modifier on the new wall does nothing (seen once) | set its runtime generation to dynamic and build it again, or give known points before and behind each gap |
| A path stays blocked although a script made the collision boxes smaller | boxes set from Python (`body_setup.agg_geom`) do not renew the number of the shape (`BodySetupGuid`), so the walk map takes the old ones from the store | call `set_collision_complexity(mesh, flag)` of the `StaticMeshEditorSubsystem` afterwards: same boxes, and the way was free. Not tested in a packed game |
| The walk map is empty after a script built it, and no error came | right after a level is loaded the editor holds a lock for some seconds, and `RebuildNavigation` does nothing | wait 4 s and ask again until a known point is on the map |
| A picture that holds a number (a time, a height, a mask) shows steps on a soft edge | DXT1 keeps 5 or 6 bits of it (seen once, in a preview outside the engine) | BC7, or no compression; look at a smooth ramp |
| A digital human (MetaHuman) is bald at some distances and perfect from near | in 5.9 the builder takes the hair meshes out of steps 0, 2, 4 and 6 and leaves these steps switched on (read in its code). Epic's own actor skips them with its LODSync component; a game that takes over only the parts has none. Ours was bald while the head filled 4.3 to 8.5% of the height of the picture | photograph every step at one size, and let the import refuse hair with an empty step. After the repair the same wide shot in the game shows hair (seen once) |
| Short strand hair (a groom bound to the face mesh) stays turned the way the chest points while a look-at turns the head: from behind the person looks half bald. It fits again when the head is back in line. With hair physics on, it trails about 0.5 s behind instead | **the cause inside the engine is not known.** Ruled out by film, one switch for each film: hiding and showing the mesh, building the groom anew, cards instead of strands, groom streaming, manual skin cache, frustum culling of the interpolation. The binding was built like those of the brows and lashes, which do follow (compared, not filmed) | hair that sits on the skull and need not follow the skin gets no binding. Attach its `UGroomComponent` to the head **bone**, relative transform = `FAnimationRuntime::GetComponentSpaceTransformRefPose(RefSkeleton, HeadBone).Inverse()`, physics off for this groom. Brows, lashes, stubble and beard keep their binding, because they have to follow the skin. In a film of the same scene with the same camera the hair stays on the head (seen once, from behind and from the side). Not tested: long hair that touches the neck |
| Hair stands 20 to 30 cm out of the head for about 20 s after a person was set down somewhere else (start of the game, teleport) | probably its simulation still hangs on the old place | one `ResetSimulation()` on the groom, only when the head has moved more than 3 m within one picture: no such hair in two films. The row above looks alike and is another fault |
| For about a second after a cut the face of a digital human is smooth and too young, then its lines come | small versions of the textures are shown until the large ones are loaded. Keeping those of the **body** mesh in memory does not cover the **face** mesh, which has materials of its own | set `bForceMiplevelsToBeResident` on the face mesh and on each texture of its materials (`GetUsedTextures`), only for the few people who fill the picture. Compiled, not seen in the game yet |
| Every clip of one person is suddenly off, ours by up to 22 degrees at the hand | importing the person again put the standard MetaHuman skeleton over the one that had been fitted to the clips (seen once, calculated with and without) | fit it again in the same command, and let the game write an error when it is not |
| Out of memory while making digital humans | every opened one stays in memory: nine used 32 GB | one or two per start, print free memory |

## Scripts and builds

- `-ExecCmds="r.X 0"` needs its quotes, or the game gets a name without a value. Read the value back in the log.
- A setting marked read-only (`ECVF_ReadOnly`) [cannot be changed from the console](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/EConsoleVariableFlags), and so not with `-ExecCmds` either. We noticed no message (seen once). Set it at the start, under `[SystemSettings]` in the ini or with `-dpcvars=name=value`.
- A local variable with the name of a member of its class (ours was `Up`, and later `Clock`: it came back) is an error here, C4458, not a warning. A trial compile finds it, a check of the syntax alone does not (seen once).
- Looking along x, Unreal counts y to the **right**; mathematics and Blender count it to the left. A script that searched for a place with water on the right found the mirror image, and it came out only when somebody worked out from where headlights would come (seen once). Such a script tests one thing whose side is known, and stops when it is wrong.
- With an MCP server in the editor an agent can place things by hand: a change took 0.1 s, a picture 1 s. Do not judge light by it: one kind of its pictures left out indirect light and ignored the exposure volume, the other was small and nearly black (5.9, tried once). What is to stay also goes into the script that builds the level.
- A Python script in the editor gets no next frame. Something you just placed may not be known yet (walk areas: tick the navigation system once before you build).
- `sys.argv` is there only while a Python script loads. A script that goes on in the ticks of the editor no longer sees it: read it into a variable in the first lines (seen once).
- Importing a mesh again can cost it its simple collision. Set it again at once and repeat the walking test (seen once).
- The C++ build does not look at Python scripts for the editor. A wrong name in one shows only when that line runs, after minutes; `python3 -m pyflakes script.py` finds it in a second.
- In the table of the CSV profiler `FrameTime` is the length of the picture **before** (seen once, compared with a trace of the same start).
- A commandlet dies on functions that end with a pop-up. Run these in the full editor with `-RenderOffscreen` and quit at the end.
- A level that a commandlet has just added as a sublevel has floors that a line test falls through. Add it, save the main level, load it again, then go on building (three builds in a row were right).
- `EditorAssetLibrary.delete_asset` said True for a level, but its `.umap` stayed on the disk, and `new_level` with that name failed. Take a new name each time (seen once).
- Never clear ground by its pivot: it comes in large blocks with the pivot in the middle. Leave it out by its kind.
- Give players the Shipping build. The developer build opens a network port and the system firewall asks about it.
- Check the version list of every plugin and asset pack **before** planning with it. Many stop two or three versions behind.
