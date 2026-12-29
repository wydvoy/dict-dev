# Browser games

Checked in December 2026. Look up the current package versions when you start, and write the exact ones into `package.json`. The dictionary covers the browser under web-development, and the techniques below under `"@game-development"`.

## Choose the base

| Game | Use | Note |
|---|---|---|
| 2D | Phaser 4 | Masks and effects are now filters, and version 3 pipelines are gone. Examples for version 3 mislead |
| 3D | three.js with Vite and TypeScript | The API changes between releases, so fix the version and use its own examples |
| 3D physics | Rapier, or simple own collision | A farm or puzzle game rarely needs a physics engine |
| Interface | Normal HTML and CSS above the canvas | Sharper text, and easier on phones |

**WebGL or WebGPU?** three.js's WebGPURenderer falls back to WebGL 2, and its shaders are written in TSL. Older custom shaders and EffectComposer do not carry over. Choose one path at the start. Checked in release 0.188: ambient occlusion exists only for WebGPURenderer (`GTAONode`), the old `GTAOPass` is gone, and `PCFSoftShadowMap` was removed. So take WebGPURenderer if the look needs ambient occlusion, and set `forceWebGL: true` if every device should follow the same tested path. WebGLRenderer still fits games without it. Look into the installed package before you name a class.

## Make 3D look good

- Colour first: correct colour spaces, then ACES or AgX tone mapping, then an exposure you set once.
- An environment map for image-based light, one directional light with soft shadows, and a shadow area that fits the view tightly.
- Ambient occlusion and a little bloom on computers, cheaper or none on phones.
- Fog that matches the sky, a ground with variation and no visible edge.
- Wind in the vertex shader, and instanced meshes for grass, crops and trees.
- Models as compressed glTF from a named free library, or shaped by a script. Blender can do that without a window, as a program or as the Python package `bpy`, with real bevels and contact shading baked into vertex colours. `assets/model_kit.py` is a start. That looks better than shapes made in the browser, so try it first. Never bare boxes and spheres.
- Trees and bushes from many leaf clusters or leaf cards with their own shade and direction, not from a few smooth balls. Ground from several blended tones with clumps, bare patches and wheel tracks.

## Phones are half of "send it to my friends"

- Start from `assets/input.js` and `assets/feel.js`, which already do most of this. `references/movement.md` has the rules.
- Pointer events for mouse and touch. While one finger rests on the thumb stick, a tap with a second finger creates no `click`, so shop, buy and close buttons seem dead. React to `pointerup` on every button, and test with two real touches at once. A thumb stick or tap-to-move, buttons of at least 44 px, `touch-action: none` on the canvas.
- Safe-area insets, `100dvh`, portrait and landscape.
- A wide field doesn't fit an upright phone. Decide what the camera shows there, and mark dangers outside the picture at its edge.
- Limit the pixel ratio to 2 or less, and lower it when frames take too long.
- Sound starts only after the first touch, so unlock it there.
- Budgets as starting values: 100 draw calls, 300,000 triangles, and 10 MB before the game starts.

## The base every game needs

Build each part in the step that needs it. Saving, for example, comes after step 1.

- A fixed timestep for the rules, with interpolation for the picture. Springs and bounces need small fixed steps too, or they explode on a slow phone. Limit the time added per frame, so a sleeping tab doesn't explode.
- Pause when the tab is hidden, and decide what happens to the time away.
- Saves with a version number, in localStorage for small ones and IndexedDB for large ones. Read them carefully, because an old or broken save must not stop the game. Private windows may refuse to store, so catch that. Safari can delete a site's data after about seven days without a visit, and pages embedded in another site may lose it sooner. Ask for `navigator.storage.persist()`, and offer the save as a code or file to copy.
- Pool particles, sounds and pickups. Dispose of geometry and textures you drop.
- Relative paths in the build, so it runs from any folder of a static server.
- To share it: a static host such as Cloudflare Pages, Netlify or itch.io. The owner needs their own account, so give them the clicks. Opening the file directly does not work for modules.

## How an agent sees and controls it

- Models are looked at and measured before they reach the game: `scripts/model-sheet.py`.
- `scripts/feel-check.cjs` measures the controls and the walk, and `scripts/film.mjs` records strips of frames.
- Playwright with a headless Chromium. Press real keys and touches, and take pictures at 1440x900, 700x500 and 390x844. Panels overlap most often at the size in between.
- In test mode only, offer `window.__game` with the state as text, a function that steps time, and a way to set the random seed.
- Without a graphics card the frame rate means nothing. Count draw calls and triangles instead, and say that speed was not measured. After a change to the graphics, also compare the time per picture with the old version on the same machine. Leaves, grass and rain made of transparent cards cost pixels, which neither count shows.
- For a fault inside the running page, Chrome DevTools for agents (`chrome-devtools-mcp`) shows network, memory and where the time goes.
- Read the console after every run. One error means not done.
- Play the finished build, not only the development server.
