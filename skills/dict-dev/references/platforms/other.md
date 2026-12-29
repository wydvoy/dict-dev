# Command-line tools, servers, bots, extensions, automations and hardware

Checked in December 2026. Search the dictionary in the field that fits: `systems-infrastructure`, `networking`, `databases-data`, `data-ai`, `embedded-hardware`, `robotics`. List all fields with `python scripts/dictionary.py themes`.

Whatever it is, the order stays: one real task from start to end at full quality, a strict check by somebody who didn't build it, then more.

## One choice for each kind

| Kind | Use | What decides whether it is good |
|---|---|---|
| Command-line tool | Go or Rust for one file without anything to install, TypeScript or Python where the user has it already | Help with examples, clear exit codes, output for people and `--json` for programs, safe to run twice, a dry run before anything is deleted |
| Server or API | The language the project has. PostgreSQL behind it | A description others can build against, checked input, limits per caller, the same request twice does no harm, logs that explain one failed request |
| Background jobs | A job table or queue with retries that wait longer each time | Every job may run twice. A failed one is visible and can be started again |
| Chat bot (Discord, Slack, Telegram) | The platform's official library, slash commands and buttons | Answers within the platform's time limit, or says "working on it". Asks for the fewest rights. Works again after a restart |
| Browser extension | Manifest V3, with a framework such as WXT | Rights only for the sites it needs. The background part stops at any time, so nothing important lives only in memory |
| Editor plugin or game mod | The host's official template and version | Doesn't slow the start, survives the host's update, leaves nothing behind when removed |
| Scraper or automation | An official interface first, then a file export, then a browser | Allowed by the site, slow on purpose, notices when the page has changed instead of saving nonsense |
| AI feature or agent | `references/topics/ai-features.md` | A set of 30 or more real examples with known answers before the first prompt is tuned |
| Data, numbers, science | Python with notebooks for looking and plain files for the result | `references/topics/evidence-and-simulation.md`. Each number can be traced to its source |
| Library for others | Few functions with good names | Somebody uses it from the readme alone, on the first try |
| Hardware | The board's official toolchain, a simulator such as Wokwi or QEMU first | `references/topics/devices-and-physical-world.md`. Say what can't be checked without the device, and never drive motors, heat or mains power unseen |

## Who can work side by side

The core as plain functions with tests, the outer side (commands, routes, messages) against an agreed list of inputs and outputs, and the examples with the documentation, written by somebody who uses only the outer side. Highest effort for whatever deletes, pays, sends or can't be repeated. Low for wrappers and formats.

## How an agent sees and controls it

- Run it as the user does, from an empty folder and with the installed package, not from the source.
- Record real requests or messages once and replay them in tests.
- Feed it wrong input on purpose: empty, huge, other languages, half a file, no rights, no network, stopped in the middle and started again.
- Watch what it leaves behind: files, processes, open connections, memory after an hour.

## Handing it over

One command to install, one to try, one to remove. It runs somewhere, so say where, what it costs a month, what restarts it, and who gets told when it stops. Keys come from the environment or a secret store, never from the code.
