# Lessons: planning

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

1. **Let the owner play the game in grey, from start to end, before anybody works on how it looks.**
   Why: at build 43 an owner played the story of a game from start to end, 34 minutes. They got stuck in its most important scene, one action of the hands was so awkward that it has to be thought out anew, the choices in the main talk felt random, and the camera shook. That evening the open world was given up, and the whole script was to be written again. Faces, clothes, lawns and lamps had been built and rebuilt before. (*seen* once) It came back at once: of 336 entries that the helpers wrote into their log in the next two days, about 180 spoke only of looks and about 30 only of playing. Then the owner stopped the work on looks to feel the game first. (*measured* by a rough count of words, came back)
   Check: the plan has a date and a yes from the owner's own play, older than the first final model. Once a week count the messages and tasks about looks and those about what the player does.
2. **Then finish that one short slice to final quality before you build the rest.**
   Why: a project does not get better by itself while it grows; faults found late have to be repaired in everything built on them. ([source](https://www.slideshare.net/holtt/cerny-method))
   Check: a person who did not build it finds no placeholder, no floating object and no gliding person.
3. **Settle which finished game it should *play* like before you build the world.**
   Why: look and theme were settled, the way of playing was not. It changed after 6.5 hours, when a first part had already been built. (*measured* once)
   Check: the plan names one or two known games it plays like, and the person has said yes.
4. **Show the person fresh pictures from the running game at every milestone, unasked.**
   Why: the person had to ask three times. At the first look they saw many visual faults at once. (*measured* once)
   Check: every report has pictures or 30 s of film from the current build, with its number.
5. **Write limits for triangles, lights, memory and frame time before the first asset.**
   Why: a large studio lists late budgets among its mistakes. A script that allowed 25 loose parts in an object refused a build with 26. ([source](https://media.gdcvault.com/gdc2024/Slides/GDC+slide+presentations/Tremblay_Charles_Anatomy_of_a.pdf), *measured*)
   Check: a script prints value and limit for each asset and stops above it.
6. **Settle the shape of a large level before other systems read it, and keep it in one file.**
   Why: several systems had read the first layout, so all of them had to change when it did. (*seen*)
   Check: move one point in that file, for example the gate of a farm; every system follows without a change in code.
7. **Look up which engine version a pack or plugin supports before you plan with it.**
   Why: a pack of models stopped several versions before the engine in use, and a plugin had only an experimental beta for it. (*seen*)
   Check: the version list on the product page, with the date you read it. Look again before the last build.
8. **Let strangers play early, without help, and write down time and failures for each section.**
   Why: one studio ran 15 tests in its last ten months and repaired each section whose middle value was off target. ([source](https://www.gamedeveloper.com/game-platforms/in-depth-how-planning-derailed-playtesting-redeemed-i-uncharted-2-i-))
   Check: five players; repair a section when its middle time is over 1.5 times the plan (a guess, not tested).
9. **Check the name in the stores first, and plan the dates backwards from the release.**
   Why: a first name was already taken. Steam asks [100 dollars for each game](https://partner.steamgames.com/doc/gettingstarted/appfee), a [public page for at least two weeks](https://partner.steamgames.com/doc/store/releasing) and, for your first few games, [21 days between fee and release](https://partner.steamgames.com/doc/gettingstarted/onboarding).
   Check: search the name in every store you plan for; read the rules again before you pay.
10. **Write each word that carries the plan with its meaning in one line, and let the person confirm it.**
   Why: a plan was divided into eight chapters, one for each place. The person had meant a whole mission with many places, so all eight were parts of one chapter, and the plan was written again. Nothing had been built from it yet. (*seen* once)
   Check: chapter, mission, level, world, day: one sentence for each that the plan uses, in the person's own words, and a yes to it before the first list is made.
11. **Before anybody builds a place, draw it as a grey map: the way you expect the player to take, and for every beat what pulls them there without a word.**
    Why: a place was built first, and its way was thought of afterwards. A real player climbed the outer wall, stood on an empty plot where nothing said "this is the way in", and needed 6 and a half minutes for a stretch that the robot runs in 71 s. (*measured* once, one player; that the map helps has not been shown yet)
    Check: the map shows where the player starts, what they see first, every door and wall, hiding places, guards, the way out, and where the world ends. One row for each beat with what draws the eye: light, a gap, a sound, a sign they have met before. No row stays empty. One wall, one garden and one door beat a clever detour.
12. **Keep two kinds of text apart from the first day: what to do (a hint) and what the hero notices (a note). Hints stay silent until the player switches them on.**
    Why: a game told the player at every step what to do, and that had to go. Everything ran through one function, so switching it off would have taken the feedback along. On the first evening without hints a player switched them on again after 75 s in the first step, because the room did not show what it wanted. (*measured* once, one player) So this rule works only together with lessons 11 and 14.
    Check: play with hints off and list every key and every "show me the goal": where does the player learn of it? What only the help system says does not exist for them. Then look for each older help in a picture: one was still calculated and no longer drawn. Our own choice for signs in the world: on foot only while a key is held, in a vehicle without a map always. For somebody who is really stuck a small sign without words may come after about a minute, also with hints off. (our choice, not played yet)
13. **Let a goal name the aim, never the way, and a failure name the consequence, never the advice.**
    Why: "Look at the clock with the lamp" solves the puzzle for the player. "Get into the vault" leaves it to them. In the same way "You are losing them" is enough, and "Faster!" is advice. (our rule, a judgement; not tested with players yet)
    Check: does the line hold a tool, a direction, or a place other than the aim itself? Then it gives the way away. Can the player do now what it names? A failure says what happened: "The light found you at the door."
14. **Lay the log of a real player beside the robot's, step by step. More than three times the robot's time is a fault of the place, not of the player.**
    Why: the robot proves only that it can be done. Besides the wall of lesson 11 the player spent 3 minutes at one find and 2 at the next, and gave up: four marks looked the same, only one of them counted, and the others gave no answer. Nine of the minutes first blamed on that puzzle were an empty chair. (*measured* once, one player; "three times" is our own limit)
    Check: a table with step, player, robot. First take out the time in which nobody played: the mouse let go, no prompts, entries only at exact intervals. For each step over the limit ask what in the place says what is wanted. Marks that look the same all count. Then ask a person who has never seen it; the robot reads the place of the goal from the code.
15. **Before hints go, let somebody read the mission as a stranger, step by step: what does the goal say, what is on the screen, what can I do here?**
    Why: that took minutes and found a place that blocked everybody. The scene waited until the player stood on one exact spot, and nothing was to be seen there. (*seen* once, by reading) Before that, a reader with nothing but the pictures had found four places where a stranger would not know the way, in a run that the robot had finished.
    Check: at most six places, the worst first, each with a cure without words, for example a wide area and two seconds instead of one spot. Look first for three things: what works from one spot only, a button that does nothing and makes no sound, a goal that names a job one cannot do yet.
16. **When a game changes its kind, take out the systems of the old idea early.**
    Why: an open world became a story from scene to scene. Driving, the police that hunts the player and the map stayed for some more rounds, and every later change had to think of them. (*seen* once; what it cost was not measured)
    Check: ask of each system which scene needs it. None: it goes, in one change with a way back. Then search for everything that read it: signs, help, guards, films, the robot.
17. **Close off a part of a world with a flood fill over the real walls, not with a list written from the map.**
    Why: a list of streets to close cut off the only drive of one place and missed about 20 gaps between houses. A fill over the real collision meshes (cells of 20 cm, a body that climbs 1.25 m) found both in 15 s. "The roads really used" was wrong too: the route finder began at the nearest road as the crow flies, behind the building. The log of a whole run showed the true exit on another street; the plan would have shut the player in. (*measured* once, outside the engine; the closed world has not been played yet)
    Check: fill with nothing closed, then with plain walls on the planned lines, then with the finished pieces, each time from every place where the game sets the player. Then check what moves by itself: cars on a route, and every move of every film. One film drove a car straight through a new wall. Each barrier answers "why can I not step over it, under it or round it?" (a judgement: height, depth or a person who reacts stop us; tape, cones and chains invite). Keep the plan together with the state it was made from: calculated again, it reads its own pieces and gives another answer.
18. **Start a tense moment with the arrival of the player, not with the round of a guard.**
    Why: the guards walked their rounds by themselves. In the film the hero sat behind stones for 45 s, and nothing happened. (*seen* once) Now the arrival calls the guard, by calculation after about 10 s. (*simulated*, not seen in the game yet)
    Check: for each hiding place the seconds from arrival until something happens, at three moments of the round. Let the robot wait where a player would see something, and only for guards who could see it there.
