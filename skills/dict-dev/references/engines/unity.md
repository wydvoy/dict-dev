# Unity

Checked in December 2026 against Unity 6. Read the version from `ProjectSettings/ProjectVersion.txt` first. If this list and that version disagree, the version's own documentation wins. Search terms with `"@unity"`, or list them with `terms unity`.

## Good defaults for a small team

| Job | Use | Note |
|---|---|---|
| Rendering | URP | The Built-in pipeline is deprecated, and HDRP gets no new features |
| Rules and data | Plain C# classes for rules, ScriptableObjects for tunable content, thin MonoBehaviours | Plain classes can be tested without a scene |
| Input | Input System package with action maps | Not the old Input Manager |
| Camera | Cinemachine | |
| Interface | UI Toolkit for new screens, or uGUI if the project has it | Don't mix them on one screen |
| Light | One directional light with soft shadows, adaptive probe volumes, a volume profile with tone mapping, bloom and ambient occlusion | |
| Shaders and wind | Shader Graph | |
| Effects | Particle System, VFX Graph for very large counts | VFX Graph needs compute support, so test phones |
| Many equal things | GPU Resident Drawer or instanced rendering | |
| Creatures | NavMesh from the AI Navigation package, a small state machine | |
| Small movements | A tween library or coroutines, with values in one asset | |
| Pooling | `UnityEngine.Pool` for effects and pickups | |
| Saving | A versioned JSON file in `persistentDataPath`, written to a temporary file first | Not PlayerPrefs for game progress |
| Loading | Addressables only when memory or downloads need it | |

## How an agent sees and controls it

- Tests: `Unity -batchmode -runTests -testPlatform EditMode` for rules, `PlayMode` for behaviour with simulated input from the Input System's test tools.
- A build script called with `-executeMethod`.
- Scenes and prefabs are text, but editing them by hand breaks references. Create them with an editor script.
- Screenshots come from a play mode test, not with `-nographics`.
- Unity's own MCP server is in open beta. It needs Unity 6, the AI Assistant package, a project connected to Unity Cloud, and a trial or subscription, so ask the owner first. It reads and changes scenes, objects and scripts and reads the console. Try whether it can press play or take pictures before you plan with it.

## Traps

- Old shortcuts such as `GameObject.rigidbody` are gone, and other calls change between versions. Compile early and read the log.
- Allocating every frame. Watch the garbage collector in the profiler.
- Pink materials after import mean a material for the wrong pipeline.
- Physics in Update. Use FixedUpdate and interpolation.
- "Send it to my friends" is a web build, or a zipped build per system. Test the web build on a real phone.
