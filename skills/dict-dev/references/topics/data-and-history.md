# Data and history

**Use when** people put in something they would hate to lose, or the value grows with what is stored: records, projects, saves, documents, measurements.
**Dictionary:** databases-data/relational-core, databases-data/migration-governance, databases-data/backup-recovery, databases-data/storage-engines, data-ai/data-engineering, console-development/platform-services

## Thin and built out

| | Thin version | Built-out version |
|---|---|---|
| Model | Tables that mirror the screens | Objects and relations that mirror the domain, with one name per thing |
| Change | Overwrites | History: who changed what, when and why, with undo and compare |
| Input | Typed by hand | Import from what people already have, with preview, mapping and a report of rejected rows |
| Output | Locked in | Export in an open format that can be imported again without loss |
| Offline | Fails | Local copy, queued changes, defined merge |
| Growth | One schema forever | Migrations that run on real data, can be repeated and can be rolled back |
| Loss | Backups exist | Restores are rehearsed, with a known maximum loss and recovery time |

## Practices

- List the five questions people will ask of the data in a year. Choose the structure that answers them.
- Separate facts (what happened) from conclusions (what we think it means). Keep the facts, recompute the conclusions.
- Decide for each class of data how long it lives and what deleting it really removes.
- Give every record a stable identity that survives renames, imports and merges.
- Plan for dirty data: duplicates, missing values, wrong units, impossible dates.
- Use the largest, oldest and strangest real file you can get as the standard test input.

## Same problem in other fields

- Version control: branches, comparison and merge for drawings, contracts, recipes or lesson plans.
- Archaeology: record where something was found before moving it. Keep the source with the value.
- Game saves: several slots, autosave at safe points, a readable error when a save is from a newer version.
- Accounting: never edit a booked entry, add a correcting one.

## Settle by prototype

The data model. Load real data from three different sources and answer the five questions with plain queries before building any screen.

## Proof

- Export followed by import gives an identical dataset.
- A restore from backup into an empty system, timed.
- The migration run against a copy of production-size data, twice.
- Undo after each kind of change returns the exact earlier state.
