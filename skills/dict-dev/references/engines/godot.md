# Godot

Checked in December 2026, when 4.7 was current. Read the version from `project.godot` and `godot --version` first. If this list and that version disagree, the version's own documentation wins. Search terms with `"@godot"`, or list them with `terms godot`.

## Good defaults for a small team

| Job | Use | Note |
|---|---|---|
| Language | GDScript with static types | C# only if the owner knows it. Check web export support first |
| Structure | Small scenes, signals upwards, calls downwards, few autoloads | |
| Data | Custom Resources for tunable content | |
| 2D maps | TileMapLayer nodes with terrains | The old TileMap node is deprecated |
| Characters | CharacterBody2D or 3D with `move_and_slide` | Physics in `_physics_process` |
| 3D physics | Jolt | The default in new 3D projects since 4.6 |
| Animation | AnimationPlayer and AnimationTree, Tween for small movements | |
| Light in 3D | Directional light with shadows, WorldEnvironment with tone mapping, ambient occlusion and glow | Forward+ on desktop. Mobile or Compatibility for phones and web, where some effects are missing |
| Many equal things | MultiMeshInstance | |
| Effects | GPUParticles, with CPUParticles where the web build needs it | |
| Creatures | NavigationAgent and a small state machine | |
| Touch | The built-in virtual joystick from 4.7 | |
| Interface | Control nodes in containers, one Theme | Offsets by hand break on other screens |
| Saving | A versioned file in `user://`, written to a temporary file first | Don't load Resources from files that others can change |

## How an agent sees and controls it

- Scenes, resources and scripts are text, so an agent can write and compare them.
- Run rules with `godot --headless --script`, and check the project with `--headless --import` first.
- There is no official MCP server. Several from the community can run the game, press input and take pictures. Text files and the command line do most of it without one, so add one only for something that is missing, and look at who makes it and what it may do.
- Pictures need a real or virtual display. `--write-movie` records frames at a fixed rate.
- A test scene can press input actions with `Input.parse_input_event`.
- Export with `godot --headless --export-release "<preset>" <file>`. The export templates must match the version.

## Traps

- Code from Godot 3, such as `yield`, `KinematicBody` or `onready` without `@`.
- Node paths that break when a scene changes. Use unique names or exported references.
- A web build that works in the editor's renderer and not in Compatibility. Choose the renderer on day one.
- Web builds with threads need special headers from the server. Without them, export without threads.
