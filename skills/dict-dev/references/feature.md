# A feature in something that exists

Build it so that it feels as if it had always been there. The plan stays with you. The person gets a working feature, not a document.

Two ways this goes wrong: only the happy path works, or the feature ignores what is around it and breaks it.

## 1. Read what is there

Run the product and its tests before you change it, and look at it. Read the parts the feature touches: data, neighbouring screens or systems, saved state, tests, naming and style. Note the engine and version.

Before you build, say in one or two lines what you will build and what you assume: "I'm adding fishing at your pond, with your inventory and shop, and no way to lose anything because the game is cozy." Then go on, unless the choice is expensive to undo.

## 2. Plan it for yourself

- **The first thing they will try.** It must work and make sense without reading.
- **Rules and numbers,** exact enough to code. If it touches the economy or the difficulty, do the arithmetic against what exists.
- **Every state:** first use, nothing there, too many, interrupted, failed, and a save or data from before this feature.
- **Feedback:** what they see and hear, also when something is refused.
- **Tools:** for each part the feature needs (a model, a clip, a sound, a screen, rules), the tool that makes it best here, what the project already uses first. A larger feature gets a short table from `references/tool-plan.md`, with effort and proof for each part.
- **Seams:** everything it shares with the rest, such as input, camera, interface, saves, sound, pause and performance.
- **What an expert would raise first** that they did not mention. Build it in if it belongs. Go deeper into this one feature, not wider.
- **A choice you can try:** if two ways are open and an experiment can settle it, build both small, look, and keep the better one. Ask only about taste.

**If the wish is about looks,** the rules stay as they are and the picture is the feature. Take a fixed set of pictures first: the start, the main action, a full scene, each kind of weather or time, on a phone and a computer. List the faults in them, repair the largest areas first (ground, trees, sky, light), and take the same set again. If an older plan for the project contradicts a look rule here, the owner's complaint decides.

If one area decides it, read that file in `references/topics/`.

## 3. Build it

Smallest working version first, inside the real product. Then the other states, then the polish. Follow the style of the code that is there. Leave unrelated code alone.

## 4. Play and repair

Use `references/play-and-repair.md`. The player checks the new feature and also the things that worked before, with an old save where there is one.

## 5. Report

What it does and how to try it. What you chose for them. What you checked, and what only they can judge.

## Only if they ask for a prompt

Write `<feature>-feature.md` with the headings In plain words, What exists, What matters most, How it works, Rules to check, Build it in steps, Leave out. The tables are the ones in `references/whole-product.md`. Run `python scripts/dictionary.py check feature <file>`, and do not build.
