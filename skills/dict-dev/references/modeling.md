# A 3D model at full effort

How to build a model by script in Blender that somebody would pay for. `references/look-and-models.md` decides what it should look like. This file is the way there. It applies to the player model, creatures, vehicles, buildings and every prop seen up close.

A cheap model comes from stopping after the first version that can be recognised. That version is the start.

## Blender without a window

- **Two ways:** the package (`pip install bpy`, one Python version per release, so read which) or an installed Blender: `blender -b --factory-startup --python-exit-code 1 -P build.py -- <own arguments>`. `--python-exit-code` makes a crash visible. Without it Blender ends as if all was well.
- **Pictures:** without a graphics card or display only Cycles draws. Workbench and EEVEE end without a picture and without an error. Cycles with 12 to 24 samples and noise removal takes a few seconds for a small picture.
- **One script builds the model from nothing.** Every number that matters has a name at the top. Never repair the finished file by hand, or the next change loses it.
- **Prefer data to operators:** `bmesh` and `mesh.from_pydata` don't depend on what is selected. Operators need the right object active and the right mode.
- **Reading glTF back:** set `guess_original_bind_pose=False`. The guess tears some skeletons apart as soon as a clip plays.
- **With a live connection:** Blender Lab's official MCP server shares an open Blender. It is good for looking something up in the manual and for arranging a scene with the owner watching. It runs any code it gets, so work on a copy.

## Start from the kit

`assets/model_kit.py` does what every model needs and what usually takes the first hour. Copy it beside your build script and read its first lines:

- **Living and soft shapes** as distance fields (`ball`, `limb`, `block`, joined and cut softly), turned into a mesh. The light version is laid out in even quads that follow the form, so joints bend cleanly. Thin parts such as ears and eyelids need `even=False`.
- **Made things** from `tube` (straps, tails, horns), `turned` (bells, wheels, bottles) or your own corners, with bevels.
- **Painting by rule:** colour, roughness and metal for each corner from its place, the way it faces, worn edges and soft irregular patches.
- **`finish()`** lays out one texture for all parts, bakes colour, shine, normals and contact shadow from the detailed version, and writes a small `.glb`. A character with six parts takes about half a minute at 1024 pixels.

It builds what you describe and nothing more. A beautiful model still comes from the passes below. If you bake without it, know this: join the detailed objects first, because Cycles prepares the scene again for each one. Turn all faces outwards, or they bake black. Set the margin to 0 when several parts share a texture and fill the gaps afterwards, or each part paints over its neighbours. Search for detail within about one percent of the model's size: less leaves holes, more picks up the neighbour.

**Size.** Build people and most things in real metres. If everybody in the game is tiny, such as a mouse in a clock, let one unit be the character's height for the whole game, because physics and shadows get inexact at three centimetres.

## Look after every pass

```
python scripts/model-sheet.py model.glb --drawing front.png --budget 20000
```

One picture shows it painted, as grey clay in low light, as a black outline and at play size, from four sides. The text lists holes, faces without area, missing texture layout, bones and weights, size in metres and how much of the outline matches the drawing. `--close .7,1` adds close-ups of the head. **Open the picture and look at it.** Write down the three worst things, repair the worst, and do it again.

## The passes

Finish one before the next. Going back is normal, skipping ahead is not. Without a drawing from the owner, make three quick versions of passes 1 and 2 that differ in body, posture and the one personal thing, look at their outlines side by side, and take the best.

| Pass | What you do | Done when |
|---|---|---|
| 1. Reference | Three to six photos or drawings of the real thing, and the picked drawing. Write down what makes it that thing: proportions as numbers, where it is thick and thin, how it is made, where it wears | Ten facts in numbers or plain words. If no picture can be reached, write them from knowledge, say so, and ask the owner for a photo |
| 2. Big shapes | Three to seven simple masses at the right size in metres, nothing else | The black outline alone says what it is, from two sides and at 64 pixels |
| 3. Middle shapes | What the masses are made of: planes of a face, folds, panels, planks, the way parts meet | Grey clay in low light looks finished without colour. No large area is empty, no area is busy everywhere |
| 4. Edges | No edge in the world is perfectly sharp. Bevel with two or three steps, wide where hands and weather reach. Then weighted normals, so flat faces stay flat | Every edge catches a thin line of light |
| 5. Small shapes | Seams, screws, stitches, chips. On a detailed copy or as loose pieces above the surface, meant for the bake | They sit where the thing is built, used or damaged, and nowhere else |
| 6. The light version | Fewer triangles, kept where the outline bends and where joints bend. Loops around elbow, knee, shoulder, mouth and eyes | The outline doesn't change at play distance |
| 7. Texture layout and bake | Seams in hidden places, equal scale, space between islands. Bake normals, contact shadow and curvature | No stretched checkerboard, no black or doubled patches |
| 8. Surface | Base colour with slight changes over large areas, roughness that differs by material, wear from curvature, dirt from contact shadow | Each material can be named from its shine alone |
| 9. Skeleton and weights | `references/animation.md`, section 3 | The widest poses hold: arms up, deep crouch, longest step, closed fist |
| 10. In the game | Export as glTF, load it in the game's light at the play camera, make distance versions | It stands beside the picked drawing and nobody asks what happened. Colours and metal look as meant there: tone mapping shifts them, and metal without an environment to reflect is black |

Player model and landmark: at least eight rounds in all, most of them in passes 2 and 3. A prop seen up close: five. A prop in the background: two.

## Which way for which shape

| Shape | Way |
|---|---|
| Furniture, tools, machines, buildings | Boxes and profiles with real thickness, boolean cuts, bevel, weighted normals. Build it from the parts the real thing has |
| Round and turned: bottles, lamps, columns | A traced profile, turned round an axis |
| Pipes, cables, straps, horns, branches | A curve with a cross-section that changes along its length |
| Bodies, faces, animals, rounded stone | Distance fields joined softly, or simple masses with a voxel remesh, smoothed and cut with planes. Then the light version with clean loops |
| Cloth | The body's shape moved outwards, open edges with thickness, folds from where it is pulled. Or a cloth simulation run once and frozen |
| Hair, fur, feathers, leaves | Clumps with thickness and a direction, from large to small. Cards only at the fringe |
| Rock and ground | Large planes cut first, then noise in three sizes, small noise only on the surface |
| Many alike: roof slates, bricks, planks, scales | One piece with bevel, placed by script with small differences in turn, size and shade |

**What gives it away as cheap:** parts pushed through each other without a joint, everything equally large, perfect mirror symmetry, equal spacing, same roughness everywhere, details spread evenly, cylinders with eight sides in the outline, hands like mittens, eyes stuck on instead of set in.

## Make the second one faster

Write each solved piece (a bevelled plank, a hand, a fold, the bake, the export) as a function in a small kit file. After the owner has accepted the first model, the kit and its sheet are the recipe, and more of the same can go to helpers at medium effort. The next player model or landmark starts at pass 1 again.
