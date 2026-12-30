# Lessons: the camera in films and talks

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

The basics (distance, faces, walls, wide pictures) are in lessons 4 to 10, 16 and 21 of [lessons.md](lessons.md).

1. **Draw a shot outside the engine before you ask for a film.**
   Why: the real models as grey shapes, seen through the game's own lens, take about a second a picture. Held against one picture of the game the tool was right within about 1 degree. (*measured* once) Two numbers had been wrong before: what lies between the black bars, and how much wider the picture is at 21:9 (ours: 1.344 times).
   Check: the tool first draws a picture that the game has already made. Only then believe it about a new one. It says what covers what and how large it is, nothing about light. Hold chin and top of the hair against the edge of the bars, not of the screen. It also works backwards: with the film's own camera numbers a picture of the game tells where a window, a head or a hand really is.
2. **Before you move a camera, find out what cuts the picture.**
   Why: it looked like the black bar and was the edge of a desk. Higher and farther back would have made it worse; lower was the cure. The end of a wall 1 m before the lens fills a third of the picture. (*simulated* once each)
   Check: switch off the suspects one by one in the drawing: bar, furniture, wall beside the lens. When a wall pushes the camera nearer, the lens opens too, or the hair is cut off. A person who is sent to a mark stops before it (ours 60 cm), so the camera aims at where they stop.
3. **Measure how long a talk stays between the same two cameras. The number of cuts says nothing.**
   Why: a talk had 18 cuts in 57 s and still felt like one picture, because they went to and fro between two cameras for 46 s. (*measured* once)
   Check: a script prints the longest such stretch for each talk. Three cures without a new word: the picture goes to what the words are about, the speaker walks under a cut, or the talk moves to a moment in which the player's hands are busy. A silence can belong to the player: show the next prompt as soon as the words are gone. With only two pictures, begin and end with the one from where the player came, and keep the nearer one for the sentence that matters. (our choice)
4. **Show the whole place first, and never a hand without its face.**
   Why: without the first nobody knows where they are, without the second nobody knows whose hand it is. (a judgement from watching our films) When a camera came near, it also showed that a hand did not touch the thing: one clip with one fixed spot had served five things for weeks, and a back had hidden it. (*seen* once)
   Check: every camera that comes near gets a look at the point where hand and thing meet. A black thing seen from its edge in front of black is an empty hand: give it a light edge. From behind, a fist beside a door frame looked like a fist on the knob: compare it with a picture in which the knob is in free view, and take the place of the knob from the leaf of the door. When a hand cannot do a thing visibly, such as pouring from a cup with its lid on, show the face of whoever hears it.
5. **Show a thing that the player has to find close and clear at the moment they find it, before a task names it.**
   Why: a task asked for a photograph of something that could be recognised only later, on a second look. So the discovery was lost. (*seen* once, not tested with players)
   Check: show somebody the picture of that moment alone and ask what was found.
6. **When a scene hides somebody, let the next one show them again on purpose, and look at the empty seat.**
   Why: a person hidden for one film stayed hidden in the next. The command that hides also took a seated driver out of the car, so the car came home empty while the log said that all was in order. Another clean-up destroyed two people and made one of them again. (*seen* once each)
   Check: read the lines "hidden" and "shown" beside what each shot is to show. "Shown" also puts a person back into the seat. Each film with somebody in a vehicle has one picture of the inside. An error about a missing actor is a hole in the story, so search the log for it before you look at pictures. When the error has gone, look at the same picture again: ours was gone, and the seat was still empty.
7. **Give a film in which one car follows another four looks.**
   Why: one film of ten seconds had all four faults. (*seen* once)
   Check: each car on its own side of the road, by the road's middle line and not by eye; a distance that one believes; the lamps of the follower; and nothing (steam, rain, a post) over the car that the player has to remember.
8. **Keep a black screen with sound to about two seconds.**
   Why: after that it looks like a crash. (our judgement, not tested with players) A still picture that hides what happens reads the same way: 11 s of a shut blind were our cure for 11 s of black, and only half of one. (*seen* once)
   Check: then show the person who acts, from behind: the back hides the hands, and one still sees that they are at work. Things that have to vanish from a room need no black either. Let them leave below the edge of the picture, and draw it with and without them on the widest and the narrowest screen: not one dot differs. (tried outside the game, not seen in it yet)
9. **When the hero looks through slats, tie the height of the eye to the look.**
   Why: at 16 cm two slats covered everything; at 8 cm one gap held a whole desk. The soft floating of the camera, 0.8 cm, is invisible in a room and moves slats 8 cm away by 6 degrees. (*simulated* once)
   Check: height of the eye = middle of the gap + tan(look down) x distance, so the gap stays in the middle of the picture. Things close to the lens get a smaller float.
10. **When something must never be seen, turn it into a number from the shot's own camera before you change the pose.**
    Why: an empty vehicle was repaired by showing the person inside again, and now a part of the face was in the picture, against the rule of that scene. (*seen* once) So the forbidden part was marked on the body, the posed body drawn from the camera of the shot, and the area in view counted, with the rest of the body in front of it: 22 square centimetres before, less than 1 after a search inside the limits of the joints. Each try took seconds and no engine. (*simulated* once) In a later run turning the head away was enough: enlarged eight times, no picture of the shot showed the face. (*seen* once)
    Check: count at both ends of the camera's way and 10 degrees to each side of it, so that a small change does not bring it back. After every repair hold the enlarged picture against all rules of the scene, not only against the thing that had been missing. Behind a window the height of the camera decides: a flat view shows what is far inside, a steep one what lies close to the glass; moving to the side hardly changes it. (*simulated*)
11. **When somebody changes places, work out every lamp, camera and hand anew, from the numbers in the source.**
    Why: a head was 58 degrees beside the middle of a table lamp, just at the edge of its cone, and got 0 lux. Moved 56 cm it gets 12, without a second lamp. From the new place one camera cut off the hair, and the check said "all right", because the old place had been typed into it. (*simulated* once)
    Check: the check reads each place from the file that the game reads. Hair ends 4 to 8 cm above the height of the body (*measured* in a picture, two people), so a check with bald heads lets a cut through. When a body turns within a shot, work out the hand after the turn.
12. **Look at the picture that comes when nobody has ordered one.**
    Why: a general camera for talks is made for two people who stand. With one standing and one lying it showed a person without a head for half of the longest scene. (*seen* once)
    Check: list the talks in which somebody sits, kneels or lies: each has a camera of its own, or a picture proves that the general one works.
13. **Finish every prop for the nearest camera that shows it.**
    Why: a grey box in a hand is fine at 3 m and ruins a film at 30 cm. An empty lit screen said nothing; two signs on it say that the call is over, and in the first try one of them lay under the thumb. Clear foil looked like cloth from near, because no hard highlight lay on it. (*seen* once each)
    Check: one row for each prop with the nearest distance at which a film shows it. Mount the finished look into a real picture of the game before anybody models it. Before you write that a small thing is missing, enlarge the picture.
