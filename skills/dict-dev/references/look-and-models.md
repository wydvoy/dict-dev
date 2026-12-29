# The look and the models

A cheap look has three causes: no decision about style, bodies stacked from balls and tubes, and detail added before light. This guide prevents them in that order.

## 1. Choose a style by seeing it

Describe two or three looks that differ in **what the world is made of,** not only in colours. "Cozy low-poly" is not a style, it is what comes out when nobody decides. Examples of a decision: a stop-motion set of wool, clay and painted wood; thick gouache where strokes follow the form; a graphic novel in six inks where light reveals colour.

Each look gets one agent and becomes **one moving picture in the real engine:** the usual play view at the best moment, with player character, landmark, weather, something near and something far, and test access to stop the clock and place the camera. Then a style sheet of half a page: shapes, edges, colours with values, surfaces, light, movement, where detail goes, what never appears, how each thing was made.

Show the owner the moving pictures and ask which one. Keep the sources, because the game grows out of the winner.

**Work on it in this order,** and don't go on while the current part looks cheap: the player model alone, the landmark, the ground, then sky, water and light, then the whole picture. Eight rounds of looking, naming the biggest gap and repairing it are normal. Two are not enough.

## 2. From a drawing to the model

Make the player model and everything seen often for this game, in its style. Free models give a skeleton, movement, a stand-in or something far in the background.

**Draw first, choose, then build.** A drawing costs cents and minutes, a model costs hours. For the player model, the important things and every place:

1. Look at how shipped games of this kind solve it, then draw several clearly different versions. The owner picks, also by mixing: "the mask of 2, the hood of 6". Make one combined drawing of the mix, and a sheet with front, side and back. For a place add a plan from above, its separate pieces and the player's view.
   Without an image service, make the versions as quick models in the game's own renderer and let the owner pick from those.
2. **The picked drawing is the target.** Settle conflicts with play on paper: if wings would cover the view, change the drawing and show it before anything is modeled.
3. **Take the way that fits the shape:**
   | Shape | Way |
   |---|---|
   | Hard and exact: tools, vehicles, buildings, furniture | Trace the drawing and model by script in Blender |
   | Living and soft: people, animals, dragons, cloth | If the owner has a service and agrees to the cost, an image-to-3D model (such as Meshy or Tripo) from the drawing, compared on one drawing first. Otherwise sculpt in Blender |
   Each thing gets its own base shape. Variants of one standard body all look like that body.
4. **A generated model is raw material.** Finish it in Blender: add missing parts, separate the fingers, cut 300,000 triangles down to 45,000 to 80,000 for a computer game with an engine, 15,000 to 30,000 for a browser game, unwrap, bake the fine detail into maps, fit the skeleton.
5. **Take one all the way through** (shape, paint, skeleton, movement, in the game, beside the drawing) before you start the others.
6. **Compare side by side** from the same angle, in the game's light. Measure the shared outline (`model-sheet.py --drawing`): under 80 percent goes back. Above that somebody who didn't build it checks proportions, main parts, face, colours and materials. Show the owner drawing and result together, and name every difference that stays.

**Tool:** Blender by script, without a window. `references/modeling.md` has the way at full effort: ten passes, which way fits which shape, and `scripts/model-sheet.py`, which shows and measures a model after every pass. At the end look at every model **in the game's own renderer** too, from four sides.

### Characters

1. **Shape and job first.** Hat, hair, coat, tool, posture: the black shape alone tells who it is. One personal thing nobody expects.
2. **Never stack balls and capsules.** Sculpt with distance fields that join softly and are cut softly, or with subdivided surfaces, then make one mesh of it.
3. Proportions with a decision behind them, for example 3.3 heads tall with large hands and boots. Neck, shoulders, wrists, fingers and ankles exist.
4. The face has planes: brow, eye sockets, cheeks, nose, mouth. A soft brow and larger eyes look kind. Thin sharp brows look angry.
5. Clothes are things, not paint: thickness at every open edge, folds where they are pulled, collar, hem, pockets, seams, wear at the elbows.
6. Put the mesh on a full skeleton with fingers, also for animals and creatures, because every movement is animated on it. Free ones with good clips exist (Quaternius, KayKit, CC0). Move its joints to your proportions and check the skin in the widest poses.
7. At play size the face is a few pixels. Shape, colour against the ground and movement carry the player character there. Test at that size too.

- **What you see is shape first, paint second.** Seams, folds, laces and knit exist in the shape or in a normal map baked from it. The paint adds colour and wear.
- **Check what arrives in the game:** the texture at its full size, each material with its own maps, colours under the game's light, which often makes skin and blue too pink. Correct them there, not in the drawing program.
- **Separate fingers,** slightly spread and nearly straight. Five for people. For animals and cartoon figures decide the number once and give every hand the same. Count them, because generated hands often have one too few or too many.
- Things fitted to an old head or hand (glasses, goggles, gloves) are fitted again to the new one.

### Buildings, props and nature

1. Three main colours and one trim colour that returns everywhere. The strongest colour belongs to the player character and the landmark.
2. No plain boxes and cylinders. Planks, slates and stones are single pieces, each with a bevel, a slightly wrong angle and its own shade.
3. Bend the big shapes: a sagging ridge, flared eaves, a wider foot, a leaning wall.
4. Big, medium and small shapes, and calm areas between busy ones.
5. Every opening has depth: frame, sill, set-back glass, light behind it.
6. Bake contact shadow into the vertex colours or a texture, tinted cool. It does more than any other single step.
7. Wear where weather would put it: streaks under sills, moss at eaves, chipped edges. Keep random differences in shade small, or a roof turns into patchwork.
8. Rock, water, foam and leaves are what most often stay cheap. Give them the style's own answer, and as many rounds as the player model.

**Budget:** make a lighter version of each model for phones and distance from the start. Count the triangles of the whole picture, including shadows.

**Characters are drawn many times,** so they get distance versions from the start: about 50,000, 20,000, 11,000 and 6,000 triangles on a computer, 20,000, 8,000 and 3,000 in a browser, made by a script that can run again.

**Variants, skins and rewards.** A variant changes the outline, not only the paint. Decide how much each rarity may do: common ones a good surface, rare ones their own shape, the rarest movement and effects of their own. First let the owner accept one base model, then draw ideas on that finished model, and build only what they pick. An idea taken from a reference is turned into this game's own.

## 3. Hands and what they hold

- **Give each object its grip:** where the palm lies, which way it points, where the second hand and the trigger finger go. Forearm, wrist and object are in one line.
- **Each grip is a pose made on the skeleton.** From there the fingers close until they touch, measured on each character's own hand. A socket on the wrist is not a grip.
- **Every state has its own hold:** carried, aimed, aimed up and down, used, running, hanging by one hand, rolling. When aiming, the object comes up to the eye and the head leans in.
- **Large ornaments fold away while aiming,** so that head and view stay free.
- **Proof:** one sheet with every hold of every object from several sides, close up, with the widest and the smallest hands. Make it again after each change to skeleton, hands or object.

How characters move: `references/animation.md`. Every movement is a clip, animated on the full skeleton or started from a recording, never a pose made by code.

## 4. Light and the whole picture

`references/games.md`, "Make it look intended", and `references/topics/visual-rendering.md` go deeper. In short: light and sky before detail, one warm and one cool side, shadows under every foot, something near, in the middle and far, and effects such as blur and glow last. If the picture only works with the effects on, the picture is not good yet.
