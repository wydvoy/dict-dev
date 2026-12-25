# Interface and navigation

**Use when** a person has to find, understand or control something on a screen, a panel or a page.
**Dictionary:** global/interface-design, web-development/accessibility-i18n, web-development/frontend-core, game-development/engine-tools-platforms

## Thin and built out

| | Thin version | Built-out version |
|---|---|---|
| States | The filled, working screen | First use, empty, partial, loading, error, offline, no permission, too much data |
| Structure | One menu with everything | Grouped by the person's task, with the frequent path shortest |
| Experts | Same path as beginners | Shortcuts, bulk actions, saved views, command palette, undo |
| Orientation | A title | People can always tell where they are, how they got there and how to return |
| Access | Added at the end | Keyboard or controller order, contrast, text size, captions, reduced motion, remapping, colour-blind safety and at most three flashes per second, specified with each screen |
| Language | Strings in code | Text expansion, plural rules, right-to-left, local formats |

## Practices

- Start from the three most frequent tasks and count steps for each. Design those first, then place everything else around them.
- Use the words people use for their things. Record them in the vocabulary and use each word for one meaning only.
- Show a signifier for every affordance. If an action is only reachable by accident, it does not exist.
- Reveal depth step by step, and always show that there is more.
- Prefer undo to confirmation dialogs. Keep confirmation for what cannot be undone.
- Specify the crowded case: 10,000 rows, a 90-character name, 14 open tabs.
- Put information in the world or the content when it belongs there, and on an overlay only when it does not.

## Same problem in other fields

- Wayfinding in airports and hospitals: decision points get signs, corridors between them do not.
- Theme parks: a landmark visible from everywhere replaces a map.
- Cockpits: normal is quiet, and only deviations ask for attention.
- Minimap and compass: an overview strip in long documents, timelines and code editors.

## Settle by prototype

Navigation structure and information density. Build clickable versions of two structures and time the same five tasks in both.

## Proof

- Time and error rate for the main tasks, by first-time and by experienced people.
- Every task completed with keyboard or controller alone, and with a screen reader where the platform has one.
- Screenshots of every state listed above, from the real build.
