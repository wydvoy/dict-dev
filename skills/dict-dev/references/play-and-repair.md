# Play and repair

The loop that turns "it runs" into "it works". Use it after every step of a build, every feature and every fix. For a feature or a fix, your own short list of what must be true takes the place of the prompt and its rule numbers, and you don't wait for the owner in between. A small fix needs one round. If the project has tests and scripted play already, use and extend those.

## Make it playable for an agent first

In step 1, before any content, the builder adds:

- **One command** that starts the product, and one that runs its tests.
- **Scripted input:** the real controls can be pressed by a script, through the same code the player uses.
- **A readable state:** position, money, day, held item, current screen, as text.
- **Screenshots** on request, at the target sizes.
- **A way to skip time** and to start in a given situation, for testing only. It is left out of the finished product, so keep a second build with it for testing, and repeat a short run with real controls on the finished one.

The engine guide says how. If the running product can't be reached at all, say so early, and test the rules in code instead.

## One round

1. **The builder** finishes the step and says what should be true now, by rule number.
2. **The player,** a different agent, gets the prompt, the start command and the rule numbers, but not the builder's explanation. It plays with the real controls, from a fresh start, and looks at screenshots from several moments: during the action, right after, and a while later.
3. **It marks each rule:** works, broken, missing or not checked. Each mark names what it saw. "Not checked" is an honest answer, and "should work" is not.
4. **It plays badly on purpose:** the wrong button, twice, too early, with no money, with a full bag, pausing in the middle, reloading, coming back a day later, and dragging the window through sizes between phone and full screen.
5. **It watches the movement** in strips of consecutive frames (`node scripts/film.mjs --help`), because a still picture never shows a reversed walk, and tries every way of controlling it, also inside a frame of another page.
6. **It compares belief with reality** over a whole run: log the state the game shows or stores (speed, damage, held item, money, who is alive) beside what really changed in the world. A meter that says 120 while the player character stands still is a fault that no single check finds. Every disagreement is a fault, and a test that never showed the fault can't prove its repair.
7. **It judges the look:** is anything a plain box, cut off, unreadable, floating, clipping or hidden behind something else? Would someone share this picture?
   **Prove a change by replaying the real thing.** Collect the moments in which it failed (falls, missed grabs, places to get stuck) from logs or recordings, replay them many times before and after, and count. What has no measurable effect comes out again, so the game doesn't fill up with rules that do nothing.
8. **The builder** gets the list of named failures and repairs the ones other rules depend on first. Then the player repeats, and earlier rules are checked again.

**Start like a stranger, four times:** a first visit, a return with a save from an older version, a restart, and a reload in the middle. Do the obvious wrong things: click the far goal first, click the background, press keys at random, wait 20 seconds. Write down what is on the screen after 0, 5, 10, 20 and 30 seconds. Builders never see these faults, because they know the way.

**Play from pictures alone.** Before the owner gets it, play whole rounds by looking at a picture every second or two, with the real controls and without reading positions or state. For each loss write whether you saw it coming. A loss that comes out of nowhere is a fault of the game: make the danger readable first, and change numbers last. A scripted player that knows where everything is proves only that the game can be won.

Pass on what earlier rounds found, so nobody repairs the same thing twice. Runs differ, so never tune on a single one.

**Play it whole once per step.** Go from a fresh start through every place and panel with the real controls, on a phone with real touches: walk to the shop, buy, walk away with the thumb where it rests. A panel that blocks walking passes every single check and still ruins the game. Then stand still for three minutes and read what the game tells a lost newcomer.

**Whoever talks to the owner starts the player.** A helper often can't start helpers of its own. So don't leave the playing to the builder: let it finish the step, then start the player yourself, then hand its list to a builder. A player without knowledge of the code finds faults that the builder's own checks passed.

**Mind the clock.** Stepping time by script is quick and exact, but it hides stutter, so play the main action once in real time too. While repairing, run only the checks the change touches, and all of them once at the end of the step. On a machine without a graphics card, take small pictures and few of them.

## When to stop

- **Everything for this step works:** show the owner.
- **Five rounds** on a feature or fix and something is still broken: stop, and say what, what was tried and what it would take. Don't paper over it. A whole game goes on in waves instead (`references/orchestration.md`).
- **Keep a state for each fault:** built, seen working, confirmed by a person. Say when a repair is weak. After a change to materials, light or camera, look at the finished package again, not only at the workshop version.
- **The same rule fails twice:** the plan for it is wrong. Change the approach, not the detail.
- **Time or budget runs out:** remove the unfinished part cleanly, so that what is left works.

## Show the owner

- What is new, in three sentences, with a screenshot.
- Exactly what to press to try it, in under two minutes.
- After a round of many changes, list first what changed in balance, feel, looks and controls, and mark each one that nobody has seen working. The owner compares the list with their play.
- One or two questions only a person can answer, about feel or taste.
- Before a longer play session, check that the finished package really writes a log, in an online game on every player's device. Afterwards count attempts against successes for each action: a key pressed again and again without effect is a fault, even if nobody complains.

After step 1 always wait for the owner's go, because everything else rests on it. Wait after later steps too, unless they said to keep going. If nobody can answer, for example in an automated run, go on alone and note what you decided.

## Whole games

This loop finds what is broken. It does not make a game good. For that, `references/judge.md` judges it like a studio, and `references/orchestration.md` describes the long run around both.
