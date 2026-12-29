# A whole game, app or tool

You write one prompt that a strong coding agent can build the whole thing from. The person should recognise their own idea in the first lines, and the builder should never have to guess.

## 1. Understand it

- **What is the one thing they are excited about?** It is usually the part they describe with feelings. It becomes priority one.
- **What do they do over and over?** That action has to feel good the hundredth time.
- **What will they tell a friend about?** If nothing in the brief answers this, bring an idea of your own. Prefer one that also solves something they complained about.
- **Did they name an existing game or product?** Take its mood and rhythm, change what they dislike, drop what they ignore. Names, characters, art and text are always original.

If there is no idea at all, run `python scripts/dictionary.py pick` and make one of the sparks into an idea.

## 2. Ask one round

Three to five questions from this list, the ones that matter most here. Skip whatever is already answered.

1. What should people remember about it? Always bring your own idea.
2. If they named something: what replaces the part they dislike, and what else stays or goes?
3. Does it end, and how long does it last?
4. What happens when the player fails or forgets something?
5. How should it look, and is there any art already? Always ask this one for a game, with the offer from "Let them see the style" below.
6. How do you see the world: from above, over the shoulder, through their eyes?
7. Alone or together? Together makes everything much harder, so say that.
8. Which engine or platform? Recommend one if they have no preference. If they want to send it to friends and named no engine, that is the browser. If they named Unreal, Unity or Godot, ask whether it is installed and what computer they have.

For an app or tool, translate the list: who uses it in which moment, what replaces their current way, what happens to their data, which device.

**Let them see the style.** Few people can describe a look, and everybody can point at one. So offer it with the style question: "I suggest **<a style in one picture-like sentence>**. If you like, I first build two or three small moving scenes of your own game in different looks, and you pick one. They run in the browser and need no paid tool. That takes about an hour." Say the real time if you know it. One look took a helper 30 to 50 minutes, and they can be made side by side.

- They say yes: build them as `references/look-and-models.md` describes, show them together with one honest pro and con each, and let them pick. The chosen scene and its style sheet go into the prompt as the target, and the build is judged against them.
- They only want the prompt: describe the suggested style exactly, and make the looks the first step of the build.
- They bring pictures or a game they love: say what makes that look work and build on it without copying it.
- An image or video service is not needed for this. Only if they ask for something like a gameplay trailer, mention that a connected video tool such as Runware could make one, and that it costs money.

## 3. Work it out

Think here, so that the builder doesn't have to. For a large or risky product, also choose three to six sentences from `references/principles.md`. A normal game doesn't need that file.

**Deeper, not bigger.** Before you add anything, answer four questions about the part that matters most, and build the answers into the prompt:

1. What would a top professional do here that nobody asked for?
2. What is the rawest material they would start from? A recording of real movement, footage of the real place, the real numbers of a sport, instead of someone's summary of it.
3. Which exact methods and tools would they use?
4. What shows that the result is right, other than the builder's or the owner's word? A measurement, a stranger who plays it, a comparison side by side with something good.

**Try what can be tried.** If an experiment can settle a choice, such as two jump heights or two ways to draw water, the builder makes both small, looks at them, and recommends one from what it saw. Taste and direction stay with the owner.

**Systems.** Name the three to five systems that together are the product, and take each one to the bottom: rules, starting values, every state (first use, empty, full, interrupted, failed, after a long break), and what the person sees and hears. If one area decides everything and `references/games.md` doesn't cover it deeply enough, read one or two files in `references/topics/`. For a game that is usually `visual-rendering.md`, `motivation-and-loops.md` or `interaction-feel.md`. `python scripts/dictionary.py topics` lists all.

**Numbers.** Do the arithmetic for the central loop. If the game has prices, growth or anything that runs out (air, fuel, health, time), write a short throwaway script that plays it twice, once wasting no time and once like a beginner who takes half as long again for everything and loses crops, lives or goods to every threat. Change the numbers until both runs fit the length you promise. Never hand over a target that your own simulation missed.

- When does the best moment happen first? For anything fun, within two minutes.
- When does each reward arrive, minute by minute, from the start to the end? List them from the simulation. A gap of more than four or five minutes without anything new to buy, see or do needs something in it, also late in the game. If chance plays a part, run many seeds and take the worst.
- How much of the time does the player only wait? Above a fifth, give them something to do or shorten the timers.
- Is one choice best every time? Then it is not a choice.
- What happens at the worst moment: no money, a full bag, two disasters at once? Every state needs a way out.

**What they didn't know to ask for.** Saving, pause, settings, sound, the first minute without instructions, their friends' devices. Add what this product needs and leave out the rest.

**Size.** The builder must be able to finish it at full quality. If it doesn't fit, cut whole systems and name them under "Leave out". Never keep a system and make its rules vaguer.

**Technology.** Fix the engine or framework and its version. Read it from the project or the machine. If you can't, name a current one and tell the builder to check it first. An installed engine also needs its compiler, disk space and source control, so the builder checks those before anything else. Choose each technology for a reason that belongs to this product.

**Tools, effort and who does what.** Go through `references/tool-plan.md`: what is really there, the best tool for each part, how much effort each part gets, who makes it, what is handed over, and the proof. It becomes the section "Tools and who does what". If the prompt will be built on another computer, what you see on this one says nothing. Then name the first choice, what to take if it is missing, and make checking the tools the first thing the builder does.

## 4. Write the prompt

Save it as `<name>-prompt.md`. Use these headings, because the check looks for them. For something that isn't a game, "The game in short" becomes "In short", "How it plays" becomes "How it works", and "Use the engine well" names what is used instead, such as "Use the browser well". Write in the person's language, but keep headings and column names in English.

```markdown
# <Name>: <what it is in one line>
<What to build, engine and version, target device. The builder's role. Who the owner is and how to talk to them.>

## The game in short
<Five sentences the owner would recognise. How it begins, what you do, how it ends, how long it takes.>

## Compared with <reference>
<Only if they named one. "Make original art, names and characters.">
| In the reference | Here |
|---|---|
| ... | Keep / Change: ... / Drop |

## What matters most
<Three priorities in order, each with the reason. What to protect if time gets tight.>

## How it plays
<The first minute with times. Then each system in a short paragraph or a table, with exact rules and starting values.>

## How it should feel
<Timings, input, camera, and what each main action shows and plays.>

## How it should look
<One style in concrete words: shapes, colours, light, shadow, motion. Where models, textures and sounds come from.>

## Use the engine well
<Each technology and the job it does here. What to avoid in this version. How the builder can run it, see it and control it alone.>

## Tools and who does what
<In two or three sentences: what to check and install first, what may cost money, what runs side by side, what is handed over in which form.>
| Part | Tool | Effort | Made by | After | Proof |
|---|---|---|---|---|---|
| <what the person sees, hears or relies on> | <the exact tool and way, and what to take if it is missing> | <level and number of rounds> | <role> | <what must be finished before> | <what is looked at or measured> |

## Rules to check
| # | Rule | Depends on | How to see it |
|---|---|---|---|
| R1 | <one rule from above that can be true or false> | - | <what to do in the running product, and what must happen> |

## Build it in <n> steps
<How to work: one step at a time, play, repair, show the owner, wait for their go.>
| Step | Build | Done when |
|---|---|---|
| 1. <name> | <the smallest thing that contains the best moment> | <an observation that can fail> |

## Leave out
<What is not in it, and why.>
```

**Example of the depth.** Thin: "Crops need water to grow." Built out: "A crop grows one day each night if its tile got water that day. A dry crop pauses and never dies. Any ditch tile joined to the spring by a side fills at 4 tiles per second and waters the 8 tiles around it."

How to fill it:

- **A game starts with the target look:** two or three moving pictures in different styles, and the owner picks one (`references/look-and-models.md`). Name the styles in the prompt.
- **Then one finished minute and nothing else.** One small place, the player character, the main action, the camera and every way of controlling it, on every target device, at the quality of the finished game. The builder's own test access belongs here too. No menu, no shop, no save. A strict judge has to pass it before anything else is built.
- **For an app** the same holds for its one central task.
- **The gates.** Put the lines of `references/last-gate.md` for a game, or `references/app-gate.md` for anything else, that fit this product into the prompt: the first list as "Done when" of the first minute, the second as the last step. Without them builders widen first and test only what they thought of.
- **Tools and who does what:** one row for each part, normally eight to fifteen. The player model, its movement, the world, the light, the rules, the sound and the playing are never one row. The two or three parts that carry the game get the highest effort, and the table says so.
- **Six steps are normal,** fewer for something tiny. Each ends in something the owner can try.
- **Rules to check** covers every wish in the brief and every rule the game would break without. Ten to thirty rows. "Depends on" names the rows that must work first.
- **The working rules.** Name the skill files for each step and don't copy them, because the person usually builds in the app you are in now. Only if they said that somebody or something else will build it, put the short version of `references/orchestration.md`, `references/play-and-repair.md`, the controls from `references/movement.md` and the score table from `references/judge.md` into a second file beside the prompt, `<name>-working-rules.md`, and let the prompt point to it. The prompt itself stays about this product.
- **Pictures before places and people.** For a game that has to look good, plan the drawings as a step of their own: key pictures of play, player character, places, important things, interface. The owner picks from them, and each pick becomes the target of its build. Code is split by job from the first day (rules, body, picture, interface, sound), because a game in one file can't be polished.
- **Waiting for the owner.** The prompt says both cases. If someone can answer, show step 1 and wait for their go, and do the same after later steps unless they said to keep going. If nobody can, go on alone, note the decisions, and stop with a finished smaller game rather than a broken bigger one.
- **Length:** 2,000 to 3,500 words outside the tables for a full game, about 1,200 for a tiny one. An app or tool needs 1,200 to 2,500. The check prints the count. Cut what is said twice, never the numbers.
- **Style:** plain words, one idea per sentence, no praise words. Replace "smooth" with what the person would see. Mark a hard limit as "must", and everything else is a starting value the builder may tune.

## 5. Test the prompt

Run `python scripts/dictionary.py check <file>` and fix what it finds, or decide that it is a false alarm. It only finds gaps in form. Whether the game is any good is up to the questions below.

Then give a fresh helper only the brief and the finished prompt, and ask:

1. Which wishes from the brief have no rule?
2. Where would you have to guess to build this? List each spot.
3. Recompute the numbers from the text alone. What doesn't add up?
4. Play the first five minutes in your head, and then minute thirty. When is it boring or confusing?
5. Which sentence could stand in any other game's prompt?

Repair what it finds. One round is enough, two if the core changed. Without helpers, answer the questions yourself, reading only the file.

## 6. Hand it over

In the chat, short and in plain words:

- the idea in one or two sentences, and where the file is
- what you kept, changed and dropped from the reference, if there was one
- what you added, naming the two to four expert terms that matter most and what each does for the player
- what it will be made with, what has to be installed or paid, and which part gets the most effort
- what you decided for them, and what is still a guess
- what step 1 will be

End with one question: build it now, change something, or keep the prompt? If they already asked you to build it, start right away. A full build is long and costs money, so never start one unasked.

When you build a game, follow `references/orchestration.md`. For anything else follow the prompt step by step with `references/play-and-repair.md`.

## If a prompt exists already

Change that file instead of starting over. Run the check first to see what is missing, and leave good sections word for word. "Not cozy enough" is not a small edit. It rejects the core, so change the core rule and carry it through every section. Keep exactly what they praised.
