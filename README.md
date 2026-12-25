# The dict.dev skill

You know how your game should feel, but not what it's called. Say it in your own words. This skill gives your coding agent a dictionary of over 17,000 terms from games and software, so it can find the right concept and plan from there.

"The jump feels unfair" becomes "add 100 ms of coyote time", which can be built and checked.

You can browse the same dictionary at [dict.dev](https://dict.dev).

## What it does

It works out which of three jobs you mean:

- **A new game or app:** asks a few questions, then writes one complete build prompt.
- **A new feature:** plans it, builds it and checks it.
- **Something broken:** finds the cause, repairs it and shows that it works.

It has extra guides for Unreal, Unity, Godot and web games.

## Install

With [Node.js](https://nodejs.org) installed:

```sh
npx skills add wydvoy/dict-dev
```

Or copy the folder `skills/dict-dev` from this repo into your agent's skills folder:

| Agent | Folder | How to call it |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/` | `/dict-dev` |
| Codex | `~/.agents/skills/` | `$dict-dev` |
| Empryo | `~/.empryo/skills/` | "Use the dict-dev skill" |

Then describe what you want:

```text
/dict-dev I want a small farming game, but I hate watering. Rain should do it.
```

## What it runs on your computer

The skill is mostly text that your agent reads. It also has a few scripts:

| File | What it does |
| --- | --- |
| `scripts/dictionary.py` | Searches the dictionary and checks a finished prompt. Needs Python, nothing else. |
| `scripts/film.mjs` | Takes pictures of a web game's movement, so faults can be seen. Needs Playwright. |
| `scripts/feel-check.cjs` | Tests the controls of a web game in a local browser. Needs Playwright. |
| `scripts/test_dictionary.py` | Tests `dictionary.py`. |

**It goes online for one thing.** At most once a day, `dictionary.py` downloads the newest dictionary from [wydvoy/dev-duden](https://github.com/wydvoy/dev-duden) and keeps it in `~/.cache/dict-dev`. The request carries nothing from your project. If the download fails, it uses the copy it already has.

`dictionary.zip` is the copy that comes with the skill. It holds only Markdown files, and you can open it like any other zip.

Your agent still does the work with its own tools and permissions, so check what it asks to run.

## Test it

```sh
python skills/dict-dev/scripts/test_dictionary.py
```

## Something missing or wrong?

Open an issue here for the skill. For a term, use the [dictionary's issues](https://github.com/wydvoy/dev-duden/issues).

## License

The skill is under the [MIT license](LICENSE). Two parts have their own terms:

- `dictionary.zip` comes from [dev-duden](https://github.com/wydvoy/dev-duden) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The copy leaves out the simpler explanations shown on the site.
- Some working principles are adapted from pstack by Lauren Tan, under the [MIT license](skills/dict-dev/references/LICENSE-pstack).
