# Desktop programs

Checked in December 2026: Tauri 2.13, Electron 45. Read the versions in the project first. Search terms with `"@desktop-applications"`. For the inside of the window, `web.md` applies too.

## Choose the base

| Situation | Use | Note |
|---|---|---|
| Small, starts fast, a window with web technology | Tauri 2 | Installers of a few megabytes. It draws with the system's own browser part, so Windows, Mac and Linux differ slightly. Needs Rust to build, but little Rust to write |
| Must look the same everywhere, or needs Node packages, or a Chromium feature | Electron | Installers around 100 MB and more memory, in return the most examples and the simplest testing |
| Only Windows, deep in the system | WinUI 3 or WPF with .NET | |
| Only Mac, should feel like a Mac program | SwiftUI | Needs a Mac |
| Python exists already and it is a tool for few people | PySide 6 | Packing it is the hard part, so try that first |
| Terminal program | See `other.md` | |

Ask one question if it is open: "Only for you, or should others install it?" It decides installers, signing and updates.

## What makes it a desktop program

- It remembers window size and place, also after a screen was unplugged.
- Menus and shortcuts of the system, undo everywhere, drag and drop, open with double click, several windows where that helps.
- Files are written to a temporary file and then swapped, so a crash never leaves half a file. Recover unsaved work after a crash.
- Settings and data lie where the system expects them, not beside the program.
- Dark and light mode, 100 to 300 percent scaling, two screens with different scaling.
- Long work runs outside the window's thread, shows progress, and can be stopped.
- It starts in under two seconds and uses almost nothing while hidden.

## Who can work side by side

The core (files, data, long work) without a window and with tests, the screens against that core's agreed commands, and the installer with updates. The installer lane starts in the first week and not at the end. Highest effort for the core and for everything that writes the person's files.

## How an agent sees and controls it

- **Electron:** Playwright starts the packed program itself (`_electron.launch`) and takes pictures.
- **Tauri:** the page alone in a browser with the commands replaced for quick work, then the real program through WebDriver. WebdriverIO's Tauri service covers Windows, Linux and, with its plugin, Mac.
- **.NET and native:** UI Automation on Windows, XCUITest on a Mac.
- Test the installed program on a clean machine or user account: install, first start, open a file, update from the version before, remove.

## Safe by design

The window shows content and doesn't get the system. In Electron keep `contextIsolation` and the sandbox on, `nodeIntegration` off, and offer a few named functions through a preload script. In Tauri allow only the commands and folders each window needs. Check every path that comes from the window. Outside web pages open in the person's browser.

## Handing it over

- **Windows** warns about unsigned programs, and computers with Smart App Control on refuse unknown ones. A certificate removes that only after a while, because trust grows with downloads. Sign every release with the same one.
- **Mac** needs an Apple developer account, signing and notarization, or people have to allow the program in the settings.
- **Updates:** signed, in the background, never in the middle of work, and with a way back. Test the update before the first release, because the first version decides whether a second can ever arrive.
- For a few friends: say honestly which warning they will see and what to click.
