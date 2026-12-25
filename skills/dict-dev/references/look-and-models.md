# The look, the models and how they move

A cheap look has three causes: no decision about style, bodies stacked from balls and tubes, and detail added before light. This guide prevents them in that order.

## 1. Choose a style by seeing it

Describe two or three looks that differ in **what the world is made of,** not only in colours. "Cozy low-poly" is not a style, it is what comes out when nobody decides. Examples of a decision: a stop-motion set of wool, clay and painted wood; thick gouache where strokes follow the form; a graphic novel in six inks where light reveals colour.

Each look gets one agent and becomes **one moving picture in the real engine:** the usual play view at the best moment, with hero, landmark, weather, something near and something far, and test access to stop the clock and place the camera. Then a style sheet of half a page: shapes, edges, colours with values, surfaces, light, movement, where detail goes, what never appears, how each thing was made.

Show the owner the moving pictures and ask which one. Keep the sources, because the game grows out of the winner.

**Work on it in this order,** and don't go on while the current part looks cheap: the hero alone, the landmark, the ground, then sky, water and light, then the whole picture. Eight rounds of looking, naming the biggest gap and repairing it are normal. Two are not enough.

## 2. Model it yourself

Make the hero and everything seen often yourself, in the style. Free models give a skeleton, animations, a stand-in or something far in the background. A free hero makes the game look like every other game that uses it.

**Tool:** Blender by script, without a window: `pip install bpy` (needs the Python version it names), or an installed Blender with `--background --python`. Model, unwrap, bake and export glTF there. Look at every model **in the game's own renderer,** from four sides.

### Characters

1. **Shape and job first.** Hat, hair, coat, tool, posture: the black shape alone tells who it is. One personal thing nobody expects.
2. **Never stack balls and capsules.** Sculpt with distance fields that join softly and are cut softly, or with subdivided surfaces, then make one mesh of it.
3. Proportions with a decision behind them, for example 3.3 heads tall with large hands and boots. Neck, shoulders, wrists, fingers and ankles exist.
4. The face has planes: brow, eye sockets, cheeks, nose, mouth. A soft brow and larger eyes look kind. Thin sharp brows look angry.
5. Clothes are things, not paint: thickness at every open edge, folds where they are pulled, collar, hem, pockets, seams, wear at the elbows.
6. Put the mesh on a skeleton with fingers. Free ones with good clips exist (Quaternius, KayKit, CC0). Move its joints to your proportions and check the skin in the widest poses.
7. At play size the face is a few pixels. Shape, colour against the ground and movement carry the hero there. Test at that size too.

### Buildings, props and nature

1. Three main colours and one trim colour that returns everywhere. The strongest colour belongs to the hero and the landmark.
2. No plain boxes and cylinders. Planks, slates and stones are single pieces, each with a bevel, a slightly wrong angle and its own shade.
3. Bend the big shapes: a sagging ridge, flared eaves, a wider foot, a leaning wall.
4. Big, medium and small shapes, and calm areas between busy ones.
5. Every opening has depth: frame, sill, set-back glass, light behind it.
6. Bake contact shadow into the vertex colours or a texture, tinted cool. It does more than any other single step.
7. Wear where weather would put it: streaks under sills, moss at eaves, chipped edges. Keep random differences in shade small, or a roof turns into patchwork.
8. Rock, water, foam and leaves are what most often stay cheap. Give them the style's own answer, and as many rounds as the hero.

**Budget:** make a lighter version of each model for phones and distance from the start. Count the triangles of the whole picture, including shadows.

## 3. Movement

Sliding or reversed feet are seen at once by people and missed by tests.

1. **Plan the foot first.** While it is down it stays still in the world, so against the body it goes back exactly as fast as the body goes forward. While it is up it swings forward, eased. The heel lands, the toes leave last. Solve the legs from the feet.
2. **Steps follow the ground covered,** not the time. With a finished clip, playback speed is ground speed divided by the clip's own speed. Between 0.8 and 1.3 it looks natural, outside that change the clip.
3. Hips and chest turn against each other, arms come a little late, the head stays calm. Coat, hair and carried things follow on damped springs, and legs push the coat.
4. **Turning is drawn, not only calculated.** Controls and collision react at once, the drawn body follows: the head looks first, the body leans into the curve, clothes swing after. `assets/turn.js` shows it.
5. Every action has a wind-up, a contact and a follow-through. The hand touches the thing at the moment it changes. A carried thing hangs from the hand.
6. Standing still is a movement too: breath, a look around, wind in the clothes.

**Check it** with `node scripts/feel-check.cjs <folder> walk` in a browser game, by the same measurement elsewhere, and always with a film strip from the side.

## 4. Light and the whole picture

`references/games.md`, "Make it look intended", and `references/topics/visual-rendering.md` go deeper. In short: light and sky before detail, one warm and one cool side, shadows under every foot, something near, in the middle and far, and effects such as blur and glow last. If the picture only works with the effects on, the picture is not good yet.
