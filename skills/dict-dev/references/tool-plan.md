# Tools, effort and who does what

The same idea, built with whatever comes to mind first, looks like whatever comes to mind first. So before the first line of code, decide for every part of the product: **which tool makes it, how much effort it gets, who makes it, and what proves it is good.** Do this after the idea is worked out and before the prompt or the plan is written. For a feature, do it only for the parts the feature touches.

## 1. See what is really there

1. Run `python scripts/tools.py <project folder>`. It lists the computer, the engines and Blender, programs, project type and the names of connections (MCP servers).
2. Read your own tool list. The script can't see it. Look for: an image viewer, a browser, helpers, an open engine editor, Blender, image, sound or 3D services, hosting, a database, a phone simulator.
3. **Try each tool you plan to rely on,** once and small: one cube rendered and looked at, one test run, one page opened and photographed. Installed is not the same as working.
4. Ask the person only about what costs money, needs an account or installs something large. One line each, with your suggestion: "I'd model in Blender, which is free, a download of about 400 MB and 1 GB on the disk. May I install it?" Everything else you decide. Never read, print or store keys.

## 2. One tool for each part

List the parts of this product, then choose in this order: what the project already uses, the tool that makes this kind of thing best, the tool whose result you can **see and measure yourself.** A great tool you can't look at loses to a good one you can.

For games:

| Part | First choice | If that is missing | Proof |
|---|---|---|---|
| Player model, creatures, buildings, props | Blender by script, without a window (`references/modeling.md`) | An image-to-3D service as raw material, if the owner agrees to the cost. A free pack only for things in the background | `scripts/model-sheet.py`, then the same thing in the game |
| Movement | Recordings and hand-keyed clips on the full skeleton in Blender (`references/animation.md`) | The engine's own animation editor by script | `model-sheet.py --clip`, then film strips in the game |
| Drawings to choose from | An image service the owner has | Quick models in the game's own renderer | The owner picks |
| Surfaces | Baked in Blender from the detailed model, painted by script | CC0 sets from Poly Haven or ambientCG. Where such sites are blocked, npm packages often carry them | Close-up in the game's light |
| World and levels | The engine's editor through its connection, or a layout file that a script turns into a level | Placement by code with rules and a seed | A view from above and the walk through it |
| Light, water, weather, effects | The engine's own systems, starting from its official examples | Own shaders | The same fixed pictures before and after |
| Rules, prices, pacing | Plain code without the engine, played thousands of times by script | A table and arithmetic | Numbers from the simulation |
| Sound | Recorded CC0 sounds, layered and cut with ffmpeg | Sounds made by code | Loudness measured, and a person listens |
| Music | A CC0 piece or a service the owner has | A short loop made by code, or silence with good ambience | A person listens |
| Trying it | Scripted real input with pictures: Playwright, or the engine's test tools | A test mode that writes its state as text | `references/play-and-repair.md` |

For everything else, read the file in `references/platforms/` that fits: `web.md`, `desktop.md`, `phone.md`, or `other.md` for command-line tools, servers, bots, extensions and hardware. They list the choice for each part.

**Script or connection?** A script that builds the thing from nothing can be repeated, compared and split among helpers, so it is the first choice for models, clips, levels and tests. A live connection to an open editor is better for arranging a scene, reading errors and looking at the running game. Only one helper uses an editor at a time, and everything is saved to source control before.

**Current knowledge is a tool too.** For each part, look up the installed version's own documentation and one official example before you write against it. Search the dictionary for the part ("normal map baking", "input buffering", "row level security"), keep the two or three terms that set a rule or a number, and put them into the brief of whoever builds it. A term that nobody builds with is decoration.

**When a tool fails,** try once more with a changed approach, then take the next one from the table and note it. Don't quietly deliver something worse.

## 3. Effort where it shows

Effort is how long an agent thinks, reads and checks before it calls something finished. Spend it where a weak result spoils everything.

| Effort | For | What it means in the work |
|---|---|---|
| Highest (`xhigh` or `max`) | Player model, the main action's movement and feel, the rules everything rests on, data and money, a fault that came back twice | Reference first, two or three ways tried, at least eight rounds of look, name the worst, repair. Judged by somebody else |
| `high` | Landmarks, creatures, light and the whole picture, main screens, the first minutes, every judge and player | At least five rounds, checked in the running product |
| `medium` | Props after an approved example, more levels after a recipe, settings, menus, tests | Two or three rounds with a fixed check |
| `low` | Converting, renaming, resizing, look-ups, running checks | Once, with a check that can fail |

**How to set it:**

- **Claude Code:** write one file per role into `.claude/agents/`, with `model:` and `effort:` (`low`, `medium`, `high`, `xhigh`, `max`) in its head. It works a few seconds later. Newer versions also take the effort when a helper is started.
- **Codex:** one file per role in `.codex/agents/<name>.toml` with `name`, `description`, `developer_instructions`, `model` and `model_reasoning_effort` (`low` to `xhigh`, more on some models). Or say it when you start the helper.
- **Other apps:** the setting beside the model name. If you can't change it, tell the person once which setting you recommend.
- **No setting at all:** then the third column is the effort. Rounds and proof work everywhere.

Which one to turn: if an agent skipped steps, didn't look or stopped halfway, give it more effort. If it had everything it needed, tried hard and was still wrong, give it a stronger model. If neither helps, the brief is unclear. High effort everywhere is slow and expensive and doesn't make a rename better.

**At most a third of the parts get the highest effort.** Put the parts in the order in which a weak one would ruin the product for this person, and draw the line after the first third. If everything is most important, nothing was decided.

## 4. Who makes what

Give every part one owner. This is a full crew for a game. For everything else, the file in `references/platforms/` names the parts, and lead, screens, data and rules, look, and judge are the usual roles. A small product needs two or three, and one agent can play several, one after the other.

| Role | Makes | Works with | Effort | Starts when |
|---|---|---|---|---|
| Lead | Plan, briefs, merging, talking to the owner | Everything, lightly | high | first |
| Builder of the main action | Player character, controls, camera, feel | Engine, film strips | highest | the look is picked |
| Modeler | Player model, then the landmark, then the rest | Blender by script, model sheet | highest, then medium for more of the same | the drawing is picked |
| Animator | Skeleton and every clip | Blender, recordings | highest | the player model's proportions are final |
| Picture | Light, sky, ground, effects | Engine, fixed pictures | high | one place stands |
| Rules | Goals, prices, dangers, saving | Plain code, simulation | high | at once, side by side |
| Sound | Effects, music, loudness | ffmpeg, named events | medium | events have names |
| Player and judge | Nothing. Finds faults | Real input, pictures | high | after every step, always fresh |

- **What runs side by side** touches different files and can be judged apart (`references/orchestration.md`, "Lanes"). Draw the order first and find the longest chain, usually drawing, model, skeleton, clips, game. Start that chain first, with a stand-in of the final size in the game, so that nobody waits.
- **Agree on what is handed over,** in one file that all briefs quote. For a model: format, metres, which way is front, where the ground is, names of bones and clips, triangles, texture size. For code: names of events and the shape of the data. Most lost hours between helpers are lost here.
- **One thing at a time that fills the computer:** an engine editor, a big build, a large render. Two or three helpers are plenty on a normal machine.
- **Each brief names** the tool, the effort, the files of this skill to read, the terms that count, the proof, and the owner's standing rules word for word.

## 5. Write it down

Put this table into the prompt or, when you build at once, into the project as `PLAN.md`. One row for every part that the person will see, hear or rely on.

| Part | Tool | Effort | Made by | After | Proof |
|---|---|---|---|---|---|
| Diver (player model) | Blender 5.3 by script, normal map baked | xhigh, 8 rounds | Modeler | drawing picked | model sheet without faults, outline 85 percent like the drawing |
| Swimming, turning, grabbing | 9 clips: 4 recorded and adjusted, 5 keyed | xhigh, 8 rounds | Animator | diver's proportions | strips of every clip and every change |
| Air, depth and prices | TypeScript without the engine | high | Rules | - | 1,000 dives simulated, 12 to 15 minutes to the wreck |
| Bubbles, light rays, fog | three.js, WebGPURenderer with TSL | high, 5 rounds | Picture | first reef stands | five fixed pictures, before and after |

A row that says "code" or "nice" in every column has not been decided. If two parts share a tool, a helper and a proof, make them one row.

Tell the person the short version in three or four lines: what it will be made with, what has to be installed or paid, which part gets the most effort, and what they will see first. Leave out the table unless they ask.
