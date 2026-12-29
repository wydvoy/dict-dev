# Phone apps

Checked in December 2026: Expo SDK 58 with React Native 0.88. Read the versions in the project first. Search terms with `"@mobile-development"`.

## Does it have to be an app?

A web app that can be put on the home screen needs no store, no yearly fee and no review. Take that first if nothing below is needed: work in the background, widgets, Bluetooth or health data, dependable notifications, a store presence, or heavy 3D. Say this to the person before you choose, with the cost: Apple charges 99 US dollars a year, Google 25 once.

| Situation | Use | Note |
|---|---|---|
| Both systems, normal screens | Expo with React Native and Expo Router | Builds for iPhone also without a Mac, through Expo's build service |
| Both systems, one drawn look everywhere | Flutter | |
| Only iPhone, deep in the system | SwiftUI | Needs a Mac with Xcode |
| Only Android | Kotlin with Compose | |
| A game | The game engines, see `references/engines/` | |

## What makes it feel right

- The main task works with one thumb, one hand, in sunlight, in 20 seconds.
- Buttons at least 44 points on iPhone and 48 on Android. Safe areas, keyboard that never covers the field, both directions, large text.
- The back gesture always does the expected.
- Every tap answers at once, with a small vibration only where something really happened.
- It opens where the person left it, also after the system closed it in the background.
- Without a connection it shows the last data and keeps what was typed.
- It asks for a permission at the moment it is needed, says why, and works without it.
- Lists of thousands scroll without empty gaps. Use the platform's recycling list.

## Who can work side by side

Data and sync with tests, one screen flow per helper, one owner for look and movement, and the store lane (names, icons, texts, privacy answers, test group), which starts early because it has waiting times. Highest effort for the main task's screen and for sync, high for the first start.

## How an agent sees and controls it

- Quick look: the web version of the screens in a browser at 390x844. It doesn't show how the phone behaves.
- Android emulator with `adb` for taps and pictures, on every system. The iPhone simulator needs a Mac.
- Scripted runs with Maestro: short text files that tap and check.
- Expo has an MCP server and an experimental command line for agents. Look up what the installed version offers.
- A real phone before anything counts as finished: keyboard, notifications, camera, battery, a slow old Android. Only the person can do that, so give them a link or code and three things to try.

## Into people's hands

- **First testers:** TestFlight on iPhone, up to 100 of your own team without review, others after a check of the first build, and each build ends after 90 days. Internal testing on Google Play, or the file itself.
- **Google Play with a personal account opened since November 2023:** before release, at least 12 testers have to stay in a closed test for 14 days in a row. Plan that in.
- The stores ask what data is collected, want an account that can be deleted inside the app, their own payment for most digital goods, and a login for the reviewer. Read the current rules at the start, because they change the design.
- Small repairs can go out over the air. New native parts need a new store version.
