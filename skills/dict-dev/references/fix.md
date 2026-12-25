# Something is broken or feels wrong

Find the cause, repair it there, and prove it. The plan stays with you.

Two ways this goes wrong: the symptom disappears and the fault comes back elsewhere, or the first guess is never questioned.

## 1. See it happen

Read everything they gave you. Settle what happens, what should happen, where, and how often. Then reproduce it in the running product with the shortest steps you can find. If you can't, getting a reproduction is the job, and one question to the person may be the fastest way.

A complaint can hold two faults. "It lost my farm" is the bug and also lost data.

**"Feels off" is a fault too.** Measure it: milliseconds from press to reaction, frames per second, camera lag, how often an input is dropped. Then compare with the values in `references/topics/interaction-feel.md` or `responsiveness.md`. For something covered, cut off or unreadable, try many window sizes with short and long content, and see `interface-and-navigation.md`.

## 2. Suspect more than one thing

If one measurement shows the cause directly, take it and go on. Otherwise list two to five possible causes. For each, know what you would see if it were true, and what would rule it out. The dictionary turns a symptom into suspects: search for the mechanism, such as "race condition", "tunneling", "stale cache", "delta time" or "floating point".

Test the cheap and decisive ones first. A cause that explains every symptom beats one that explains only the reported one. If all are ruled out, write new ones from what you learned. After two failed attempts at the same idea, question what both had in common.

Tell the person in one line what you suspect and what you check first.

## 3. Repair it

- Where it starts, not where it shows.
- The smallest change that removes the cause for every case, not only for the one that was reported. No cleanup on the side.
- Check what depended on the old behaviour or position, such as arrows and hints placed around a panel you moved.
- Write a test or a scripted check that fails now. Watch it fail, then fix.
- Repair what the fault already damaged, such as saves, or say honestly what is lost.
- Look for the same mistake elsewhere. Fix it if the cause is the same, mention it if not.

## 4. Play and repair

Use `references/play-and-repair.md`. Repeat the steps from section 1 and replay what worked before.

## 5. Report

What was wrong in one plain sentence, what you changed, how you know it is fixed, and anything still open.

## Only if they ask for a prompt

Write `<fault>-fix.md` with the headings In plain words, What happens, How to see it, Suspects, Rules for the fix, Done when. Suspects is a table with the columns Suspect, True if, Ruled out if. Run `python scripts/dictionary.py check fix <file>`, and do not fix it yourself.
