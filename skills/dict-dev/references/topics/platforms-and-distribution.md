# Platforms and distribution

**Use when** it must run on more than one kind of device, be installed, pass a store review, work in several languages, or be extended by others.
**Dictionary:** desktop-applications/installers-packaging, desktop-applications/auto-update, mobile-development/store-distribution, mobile-development/cross-platform, console-development/certification, recompilation-porting/porting-strategy, web-development/accessibility-i18n

## Thin and built out

| | Thin version | Built-out version |
|---|---|---|
| Reach | One layout, stretched | Each form factor gets the tasks that suit it, with one shared core |
| Platform | Runs there | Uses what the platform offers: widgets, share, shortcuts, notifications, controllers |
| Install | A download link | From link to first result in a measured time, without administrator rights where possible |
| Update | "Please reinstall" | Background, resumable, reversible, and compatible with older files and clients |
| Language | Translated strings | Formats, text length, writing direction, fonts, voice, cultural references |
| Others | Closed | A documented way to extend and automate, with limits and versioning |

## Practices

- Name the platforms and the weakest device of each. Say what is the same everywhere and what is deliberately different.
- Keep the core free of platform code. Put everything platform-specific behind one thin boundary.
- Read the store, certification or marketplace requirements at the start, because some of them shape the architecture.
- Decide the support window for old versions, old files and old operating systems.
- Write the public interface as a tutorial first. If the tutorial is awkward, so is the interface.
- Test the first five minutes on a clean machine, every release.

## Same problem in other fields

- Franchise restaurants: what is fixed in every branch and what the local owner decides.
- Book publishing: hardcover, paperback and audio share a text and differ in almost everything else.
- Electrical sockets: a stable interface outlives every device plugged into it.
- Modding communities: players keep a game alive for decades once the tools are good.

## Settle by prototype

The hardest platform. Bring one real feature to the most restrictive target first, through installation and review if possible.

## Proof

- Install, first result, update and removal recorded on a clean device per platform.
- The same file opened on every platform with the same result.
- An extension written by someone who only had the documentation.
