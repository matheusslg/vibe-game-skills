# Lessons: planning

Lessons from building games with AI agents, the most useful first. Treat every number as coming from a single game: a starting point, not a law.
**Untested** on an agent: nobody has shown yet that reading them helps.
In brackets: *measured* in a running game or a finished file, *simulated* (calculated, not confirmed in the game), *seen* (no number), *source* (with link).

1. **Finish one short slice to final quality before you build the rest.**
   Why: a project does not get better by itself while it grows; faults found late have to be repaired in everything built on them. ([source](https://www.slideshare.net/holtt/cerny-method))
   Check: a person who did not build it finds no placeholder, no floating object and no gliding person.
2. **Settle which finished game it should *play* like before you build the world.**
   Why: look and theme were settled, the way of playing was not. It changed after 6.5 hours, when a first part had already been built. (*measured* once)
   Check: the plan names one or two known games it plays like, and the person has said yes.
3. **Show the person fresh pictures from the running game at every milestone, unasked.**
   Why: the person had to ask three times. At the first look they saw many visual faults at once. (*measured* once)
   Check: every report has pictures or 30 s of film from the current build, with its number.
4. **Write limits for triangles, lights, memory and frame time before the first asset.**
   Why: a large studio lists late budgets among its mistakes. A script that allowed 25 loose parts in an object refused a build with 26. ([source](https://media.gdcvault.com/gdc2024/Slides/GDC+slide+presentations/Tremblay_Charles_Anatomy_of_a.pdf), *measured*)
   Check: a script prints value and limit for each asset and stops above it.
5. **Settle the shape of a large level before other systems read it, and keep it in one file.**
   Why: several systems had read the first layout, so all of them had to change when it did. (*seen*)
   Check: move one point in that file, for example the gate of a farm; every system follows without a change in code.
6. **Look up which engine version a pack or plugin supports before you plan with it.**
   Why: a pack of models stopped several versions before the engine in use, and a plugin had only an experimental beta for it. (*seen*)
   Check: the version list on the product page, with the date you read it. Look again before the last build.
7. **Let strangers play early, without help, and write down time and failures for each section.**
   Why: one studio ran 15 tests in its last ten months and repaired each section whose middle value was off target. ([source](https://www.gamedeveloper.com/game-platforms/in-depth-how-planning-derailed-playtesting-redeemed-i-uncharted-2-i-))
   Check: five players; repair a section when its middle time is over 1.5 times the plan (a guess, not tested).
8. **Check the name in the stores first, and plan the dates backwards from the release.**
   Why: a first name was already taken. Steam asks [100 dollars for each game](https://partner.steamgames.com/doc/gettingstarted/appfee), a [public page for at least two weeks](https://partner.steamgames.com/doc/store/releasing) and, for your first few games, [21 days between fee and release](https://partner.steamgames.com/doc/gettingstarted/onboarding).
   Check: search the name in every store you plan for; read the rules again before you pay.
9. **Write each word that carries the plan with its meaning in one line, and let the person confirm it.**
   Why: a plan was divided into eight chapters, one for each place. The person had meant a whole mission with many places, so all eight were parts of one chapter, and the plan was written again. Nothing had been built from it yet. (*seen* once)
   Check: chapter, mission, level, world, day: one sentence for each that the plan uses, in the person's own words, and a yes to it before the first list is made.
