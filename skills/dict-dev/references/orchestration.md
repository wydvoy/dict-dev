# The long run

How a good game or a large product gets made: hours of work, several agents, and a picture of "good" that nobody moves. Read it before every whole game, and before you split any work.

The evidence behind it: agents that play and repair over many rounds beat one long attempt clearly. Several agents on one linked thing do worse than one. The last version is often not the best. Repairs to behaviour break something else about once in seven times.

## The order

0. **The plan.** `references/tool-plan.md`: tools tried out, one tool for each part, effort, owner, order, proof. It lies in the project as `PLAN.md` before anybody builds, and the lead keeps it true.
1. **The target look.** Two or three moving pictures of the same moment in clearly different styles, one agent each, made in the real engine with its own models. `references/look-and-models.md` says how. The owner picks one. If nobody can answer, take the one with the best player model and the clearest play view, and note it. Its style sheet binds everybody from now on.
2. **One finished minute.** One builder makes one place, one player character, the main action and every way of controlling it, on computer and phone, at the quality of the finished game. No menu, no shop, no second level. Not "a prototype we'll polish later". Player model, movement and hands come from the start with real clips, animated on a full skeleton or started from recordings, and real grips (`references/animation.md`), because they are the slowest to change later. Code never makes a pose.
3. **The gate.** Go through gate 1 in `references/last-gate.md` (`app-gate.md` for anything that isn't a game) with proof. Then a fresh judge plays it with `references/judge.md`. While a stop is open, or controls, movement or player model are below 7, nothing else is built. More of a weak thing is a bigger weak thing.
4. **Make it great while it is still small.** Passing the gate means "good enough to work on", not "good". Keep to this one level of 60 to 120 seconds, with a start, a peak and an end, and run waves on it alone until a fresh judge would start it again without being asked and prefers it to the best comparable game you can show them. All the time that would have gone into more levels goes here: into the player character, the main action, the one surprise, the picture and the sound.
5. **The owner plays that one level.** Do this before anything is added, however good it seems to you. Send it with one question: "Would you play this again, and what bothers you most?" Their answer changes the level first. If nobody can answer, deliver the one great level and say that the rest waits for them. Five middling levels get a shrug, one great one gets a wish list.
6. **Lanes.** Only now split the work, as described below.
7. **One game again.** One owner goes through the whole picture and the whole sound: scale, colour, light, timing, loudness. Nobody else changes them meanwhile.
8. **Waves** until the target is met.
9. **Clean up** without changing anything visible: dead code, speed, size. Compare pictures before and after.
10. **Gate 2** in `references/last-gate.md`, on the finished build. The one level from step 5 passes it too before the owner gets it.
11. **The owner plays it.** What they say about feel and taste counts more than any score. Offer them to send a screen recording instead of a list: read numbers and stalls from it by script, look at the whole film, then trace the big faults to the code. Check their saved settings before you judge sound, speed or sizes from it.

## Lanes

Ask of every split: **can this part be judged as finished without the other part on screen?** If not, both belong to one owner.

| Lane | Contains | Side by side? |
|---|---|---|
| Body | Player character, animation, movement, camera, all controls | One owner, never split |
| Picture | Light, sky, fog, weather, water, colours, shared materials | One owner, never split |
| Objects | Buildings, props, vehicles, creatures, made to the style sheet | Yes, once one object is approved inside the game |
| Rules | Goals, dangers, prices, pacing, saving | Yes, it runs without a picture |
| Sound | Effects, music, volume | Yes, it reacts to named events |
| Screens | Menus, hints, first minute, phone layout | After the controls are settled |

- For everything that isn't a game, the same question gives other lanes. The file in `references/platforms/` names them. The order above stays the same: the look picked from moving drafts, one real task finished from start to end, a strict judge, the owner, and only then more screens.
- Where the app lets you, each role gets its own file with model and effort (`references/tool-plan.md`, section 3), so that a helper for renaming doesn't think like one for the player model, and the other way round.
- Two or three builders at once. More than you can review is too many, and on a small machine they slow each other down.
- Each works in its own copy of the project (a git worktree or folder). Shared files, names and events change only through the lead.
- An engine editor that only one agent can control stays with one builder. The others write rules, tests and content as text.

**Standing rules go into every brief.** Helpers don't know what the owner forbade, for example about commit messages, paid services or publishing. Repeat it word for word, and check the history after each merge. What the owner decides about how it plays goes into the same file on the day it is decided, with the reason.

**A brief stands alone,** half a page: the goal in one sentence, the rules to fulfil by number, what it may change and what to leave alone, how to start and test it, the style sheet, the lessons that apply, what to report. It also names the tool, the effort, the files of this skill to read, and the two or three expert terms that set a rule for this part. A task is the right size when it is one thing the player can notice and one fresh agent finishes it.

**Many similar things** (creatures, levels, props): make one completely, have it judged in the game, write down the recipe with a check, then make the rest.

## Merging

One lane at a time: rules and events, objects, body, picture, screens. After each merge run the same checks: the same film strips and pictures as before beside the last accepted ones, every way of moving, a cold start where the owner will open it, and the rules without a picture. If something that worked is worse now, the lane goes back and the main version stays as it was.

## Waves

1. A fresh judge plays the best version so far and names the biggest gap in each area, with the frame that shows it.
2. The lead picks one to three gaps that don't touch each other. Body and picture come before new content.
3. A builder finds the cause before changing anything. "The metal looks untextured" can be a fault of the light.
4. Measure old and new with the same script players, side by side in one table: share of time in each main action, average speed, actions a minute, longest quiet stretch, close calls, share of rounds won, cost of one picture. A wave that was meant to make the game livelier has to show it there.
5. Another fresh judge compares old and new without knowing which is which.
6. The new version becomes the best one only if it wins and no earlier check got worse. Otherwise throw it away.
7. Write down what was tried, so that nobody tries it again.

Two lanes work well in a wave, split by what they touch: one for rules, controls and hints, one for picture, light and camera. The picture lane first commits the places of new things, so that the other can build on them. Both get the judge's report with its pictures, and one of them merges.

**Turn or stop:**
- Same score two waves in a row: the approach is wrong, not the detail. Stop collecting small repairs and make the weak part again from zero, for example the whole view of the main action or the whole course of a round.
- Judges differ by about half a point on the same build. A smaller step than that is no progress, and one judge is no proof. Look at which version they would rather go on playing.
- Two failed attempts at one gap: the cause is a different one than you think.
- The run ends when every area reaches the target, not when the average does.
- Time or budget runs out: hand over the best version, not the latest, and say what is missing.

## Staying on course for hours

- **Files, not memory:** the wish in the owner's words, the prompt, the style sheet, the rules with their state (open, works, broken, worked before), decisions with old value, new value and reason, and what was tried. A new lead can take over from them.
- **A must-keep list.** Everything the owner praised gets its own check.
- **Rank objects by time on screen,** not by importance in the story. The place that every round leads to is often the weakest model, because nobody was asked to make it.
- **After repairs, play a whole round again.** Repairs that each pass their own check can still spoil the round together.
- **Play the merged build, not the parts.** The worst faults come in with the last merge of a good wave. The person who merges plays the first half minute of every level by hand before anyone else sees it.
- **When the judge finds what a check passed,** repair the check first, then the game.
- **Fresh eyes:** every third wave, somebody who reads only the wish and the style sheet plays from zero.
- **Nothing goes to the owner unreviewed.** Somebody who didn't build it goes through every picture and film first, beside the target. A pass means the craft is right. Whether it fits is the owner's choice, so ask that with a drawing before the work.
- **Every wait has a limit.** A test that runs longer than planned is looked at. Say what is running, and say at once when work stops and why.
- **The owner's computer stays usable.** One test game at a time, in the background, without taking mouse or focus, always under the same file name so that the firewall asks once. Check free disk space before each build, remove your own old builds and put changed settings back.
- **No new features while polishing.** Ideas go on a list for the owner.
- **The lead** plans, writes briefs, merges and plays. Whoever talks to the owner starts builders and judges, because helpers often can't start helpers.

**Without helpers** go through the same order alone, with the gate file, because the usual mistake is to build all levels in one go and judge none. Switch roles on purpose: finish building, start the product fresh, and judge from film strips and pictures only.

Parts are built on the swarm, correct, feature, reflect and autopilot skills in pstack by Lauren Tan, and the search for expert words in `SKILL.md` and the four questions in `whole-product.md` on its reframe and sharpen skills (`LICENSE-pstack`).
