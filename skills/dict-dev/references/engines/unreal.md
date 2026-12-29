# Unreal Engine

Checked in December 2026, when 5.9 was current. Read the version from the `.uproject` file or the installed editor first. If this list and that version disagree, the version's own documentation wins. Search terms with `"@unreal"`, or list them with `terms unreal-engine`.

## Good defaults for a small team

| Job | Use | Note |
|---|---|---|
| Rules and data | C++ for rules, Data Assets for tunable content, Blueprints for looks and tuning | An agent can read, compare and test C++. Blueprint files are binary |
| Input | Enhanced Input with mapping contexts | The old action and axis mappings are outdated |
| Movement | Character Movement Component | Mover was still experimental when last checked |
| Labels and states | Gameplay Tags | The Gameplay Ability System only for many abilities with costs and effects |
| Creatures and helpers | StateTree with navigation | Plain code for anything with three states or fewer |
| Light | Lumen with Virtual Shadow Maps, one directional light, sky atmosphere, height fog | Set exposure by hand, or the picture drifts |
| Dense geometry | Nanite for solid meshes | Test foliage and moving materials, they can cost more than they save |
| Many equal things | Instanced static meshes with per-instance data | One actor per plant does not scale |
| Wind and growth | World position offset in the material, material instances | |
| Scattering | PCG framework | |
| Effects and sound | Niagara, MetaSounds | |
| Interface | UMG, with Common UI if gamepads matter | Common UI's input routing is labelled beta in 5.9 |
| Upscaling | TSR | |
| Saving | SaveGame object with a version number, saved asynchronously | Save data, never references to actors |
| Big worlds | World Partition | Not for one small map |
| Models | Own ones from Blender by script (`references/modeling.md`). Fab for background and materials, with the licence written down | Export as FBX or glTF in metres, and check scale and front after the first import |

## Before the first step

Check that the engine, Visual Studio with the C++ game tools, Git with LFS and enough free disk space are there. The owner may have only an idea and no installation, so give links and clicks for what is missing.

## How an agent sees and controls it

- Build and test from the command line: UnrealBuildTool, the automation test framework with `-ExecCmds="Automation RunTests ..."`, and a packaged build with RunUAT `BuildCookRun`.
- Editor Python and commandlets create and change assets that can't be edited as text.
- The official Unreal MCP plugin (experimental, documented for 5.9) lets an agent work in the open editor: actors, Blueprints, materials, Niagara, Sequencer, PCG, tests. Turn on "All Toolsets" as well and restart, then let the editor write the settings file for your agent. Calls run one after the other, and long ones can hit your app's time limit, so start long builds from the command line. Save to source control before large changes. Only one agent controls the editor at a time.
- Rules that live in plain C++ classes can be tested without opening a map.
- If the builder can't open the editor or take pictures, it must say so at the start. The owner then has to look, step by step.

## Moving vehicles and playing together

- **Walking inside something that moves** (ship, train, submarine) is the riskiest part of such a game, so build it first, with a grey box and a second player on a slow connection. Two ways: the character stands on the moving hull, which its movement component supports, or the inside stands still and the outside world moves past the windows. The second is steadier when nobody goes outside.
- **Friends joining over the internet** needs an online service: Epic's free one with a developer account, or Steam with its own app number for release. A direct address is enough on one home network. Try the whole way with two computers in two homes early.
- One player's computer decides, the others show it at once and correct softly. Test with 150 ms delay and lost packets through the engine's network emulation.

## Traps

- Everything in Tick. Use timers and events.
- Hard references that load half the game. Use soft references for large content.
- Names invented from another version. Check that a class exists in the installed one before using it.
- Judging speed in the editor. Measure a packaged build, with `stat unit`.
- "Send it to my friends" means a packaged Windows build, zipped, tried on a second machine. It takes a download of several hundred megabytes or more, friends on a Mac or phone can't open it, and Windows warns about an unknown publisher unless it is signed. Say so before they choose the engine. The web platform is experimental in 5.9 and takes only code-based projects.
- No source control. Use Git with LFS, or Perforce, from the first minute.
