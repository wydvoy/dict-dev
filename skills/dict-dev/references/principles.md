# Principles

For a large or risky build, pick the three to six that change it, and write each as a concrete sentence about this product, in the section where it applies. A principle that would read the same in any other prompt adds nothing, so leave it out. Do not list principle names in the finished prompt.

"Ask for" shows the kind of sentence to write. It is an example, not text to copy.

## Shape of the product

| Principle | Choose it when | Ask for, example |
|---|---|---|
| Experience first | Convenience for the builder and delight for the user pull apart | "Reordering follows the finger at all times, even if that needs a separate local model of the list." |
| Outcome over intermediate steps | There is a target architecture and a temptation to keep half-steps alive | "Build straight to the event log. The old table may break between steps 3 and 5 and is deleted in step 5." |
| Subtract before you add | Something exists already, or the idea collects features | "Replace the three export dialogs with one before adding the new format." |
| Redesign from first principles | A new requirement meets an existing design | "Design the schedule as if shifts across midnight had been there from the start." |
| Exhaust the design space | A new kind of interaction or a one-way decision | "Build three versions of the timeline, use each for the same task, then keep one." |

## Structure

| Principle | Choose it when | Ask for, example |
|---|---|---|
| Foundational thinking | Data shape decides everything after it | "Define Booking, Slot and Hold first, and list every query that reads them." |
| Model the domain | Many states, flags or special cases | "An order is in exactly one of seven states. Draw the transitions, and reject everything else." |
| Make illegal states impossible | Mixed-up values or contradictory fields would do harm | "Metres and feet are different types. A draft has no invoice number field." |
| Boundary discipline | Data arrives from users, files, networks or models | "Parse the import once into typed records, report bad rows, and do not check again inside." |
| Separate before serializing | Several actors write at the same time | "Each device writes its own log. The merged view is computed when read." |
| Idempotent operations | Retries, crashes, repeated messages | "Running the nightly job twice, or killing it at any point, gives the same books." |
| Low reader load | The code will outlive its author | "A new developer can answer 'what can change the price?' by opening one file." |
| Laziness | The build invites frameworks and layers | "Use the platform's own date handling. Add no abstraction with a single user." |

## Work

| Principle | Choose it when | Ask for, example |
|---|---|---|
| Build the lever | Many similar items, edits or checks | "Write the level validator before level 2, and run it on every level." |
| Never block on the human | The agent will work alone for long stretches | "Decide reversible questions yourself and log them. Stop only for choices that are expensive to undo." |
| Migrate callers, then delete | An old interface is replaced | "Move all callers in the same step and remove the old function." |

## Truth

| Principle | Choose it when | Ask for, example |
|---|---|---|
| Prove it works | Always relevant, so make it specific | "Show a recording of two phones syncing after ten minutes offline, not a passing unit test." |
| Test behaviour, not implementation | Tests are part of the delivery | "Tests use the public commands only, and must survive a rewrite of the storage layer." |
| Explain the number | Speed, quality or cost targets | "Report p95 with run count and hardware, and name what limits it." |
| Fix root causes | Something is already broken or fragile | "Find why duplicates are created. Do not filter them in the view." |
| Attack the premise | Earlier attempts at this failed | "Two previous versions assumed people plan ahead. Test that before designing the planner." |

Adapted from the principle skills in pstack by Lauren Tan (`LICENSE-pstack`).
