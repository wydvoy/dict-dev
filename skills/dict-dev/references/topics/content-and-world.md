# Content and world

**Use when** the idea needs a lot of material to feel full: worlds, levels, lessons, catalogues, templates, datasets, generated media.
**Dictionary:** game-development/world-building, game-development/environment-art, game-development/surfaces-nature, game-development/player-motivation, game-engine-architecture/asset-pipeline, game-engine-architecture/editor-tools, data-ai/generative-media

## Thin and built out

| | Thin version | Built-out version |
|---|---|---|
| Amount | A few samples made by hand | A production method that makes the hundredth item cheaper than the tenth |
| Rules | Random placement | Placement follows causes: water flows down, shops sit on roads, hard lessons follow easy ones |
| Variety | Same item, new colour | Variation along axes people notice, with limits so nothing looks broken |
| Life | Static | Things happen without the user, and react to the user |
| Tools | Edit files by hand | Authors have preview, validation and fast iteration |
| Quality | Checked when someone complains | Automatic checks for every item, and a person for the ones that matter most |

## Practices

- Decide what is authored, what is generated and what users create. Say which one carries the identity of the product.
- Generate from causes, then let a person override any result without losing it on the next run.
- Use seeds, so any result can be reproduced and reported.
- Measure density in time, not in space or count: how long until the next interesting thing.
- Build the authoring tool before the bulk content. The time from edit to seeing the result decides the quality of everything.
- Give each item a story it can tell without text: who used it, what happened here.

## Same problem in other fields

- Biome rules: merchandising rules that decide which products appear together.
- Hydrology: dependency order in a curriculum, where everything must have a source and lead somewhere.
- Level of detail: summaries, abstracts and full text of the same article.
- Museum curation: fewer objects, each with a reason to be next to its neighbour.

## Settle by prototype

Whether the generator produces things people like. Generate 200 items, show a random 20, and count how many someone would keep.

## Proof

- A contact sheet of random, not selected, output.
- Automatic validation across the full set: no unreachable, empty, overlapping or contradictory items.
- Measured minutes of authoring work per finished item, at item 10 and at item 100.
