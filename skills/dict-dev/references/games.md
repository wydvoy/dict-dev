# Games

What experienced game makers decide early and beginners don't know to ask for. Take what this game needs. The names in `code` are dictionary themes for `python scripts/dictionary.py terms <theme>`.

## From the wish to the systems

| They say | They mean systems such as | Themes |
|---|---|---|
| "satisfying", "juicy", "punchy" | Anticipation, contact, recovery, layered feedback, input buffering | `game-feel` `vfx-particles` `audio` `input-handling` |
| "looks really good", "like a real game" | One art direction, light, shadow, tone mapping, ambient occlusion, materials, dense small detail | `art-production` `lighting-shadows` `light-transport` `camera-image` `shaders-materials` `surfaces-nature` `engine-rendering-features` `3d-modeling-texturing` `environment-art` `antialiasing-upscaling` |
| "not boring", "something happens" | Core loop, threats with a warning and an answer, pacing, varied goals | `player-motivation` `level-design` `game-balance` |
| "buy better stuff", "level up" | Sources and sinks, upgrade curve, unlocks | `gameplay-systems` `game-balance` `monetization-liveops` |
| "enemies", "animals", "villagers" | State machine or behaviour tree, perception, pathfinding, telegraphed attacks | `ai-navigation` `combat-design` `animation-rigging` |
| "big world", "explore" | Streaming, level of detail, landmarks, scattering | `world-building` `level-design` `optimization-profiling` |
| "with friends" | Authority, prediction, late joining, or simply one shared screen | `multiplayer-netcode` |
| "like in <game>" | Genre rules that players expect without being told | `game-genres` `player-slang` |
| "story", "characters" | Dialogue, quests, environmental storytelling | `narrative-design` |
| "my stuff should still be there" | Versioned saves, time away, broken files | `gameplay-systems` `engine-tools-platforms` |
| "2D", "pixel" | Tile maps, pixel-perfect camera, sprite animation | `2d-games` |

Also worth a look: `game-cameras` `game-ui` `physics-collision` `game-math` `game-production` `rendering-pipeline` `production-runtime`.

## Decide these for every game

- **The main action as a timeline.** Input, first visible reaction (within 100 ms), contact, recovery, control back. What moves, what flies off, what it sounds like, which number appears. Repeats must vary, for example in pitch.
- **Forgiveness.** Early presses count (input buffering), late ones too (coyote time), the likely target is outlined.
- **Camera.** Angle, distance, follow lag, what happens at walls and edges. It never hides the player.
- **The first minute.** The player does the best thing within 30 to 60 seconds, taught by the scene. Always one visible next step: the thing to use glows, a small moving picture shows what to do with the device in use, and the next one comes without a gap. On the first visit help comes at once, not after someone hesitates. If the player heads the wrong way, the player character shows the right one instead of standing at a shut door. The same small card explains each new idea when it first matters, and waits in the pause menu.
- **Time at the fun.** Measure by script which share of a round goes into the main action. Under two thirds, the errands around it are too long: shorten them, make them a choice, or make them fun by themselves. An errand that starts with one click and is then watched is a pause, not play.
- **One helper at a time.** A guide card, a small sign and an arrow at once teach nothing and cover the scene. New ideas get one card for a few seconds, which folds away by itself. The sign beside the thing comes only when someone struggles.
- **Alive before flawless.** Rules about faults make builders careful, and careful games are dull. Decide on purpose what is bold here: the size of the world, the speed, the freedom, the surprise. When you have to cut, cut decoration and menus, never the freedom or the variety of what can happen.
- **The loop at three sizes.** What you do every 10 seconds, every few minutes, and over the whole game.
- **Threats.** Warning, time to react, an answer that takes a decision, a loss that stings and never ends the game by surprise. Show where things are heading, not only that something is wrong: a course that turns red where it hits the rock is understood at once, a warning star is not. Every loss has to feel like the player's own mistake.
- **Reasons to act.** Go through a round second by second and ask whether the player had a reason to do something. More than a few quiet seconds in a row are a fault, unless the calm is meant. When everything is decided, let time run on quickly to the reward.
- **One action, one key.** The player aims and times it. Help corrects a small miss and never moves the player, turns the view or strikes by itself. If help is needed, it is a setting.
- **A hit counts when it could touch.** Reach on the screen and reach in the rules are the same, for players and computer opponents. A miss costs a moment.
- **Measure tries against successes for each main action,** with a player of average aim. Nearly always means it plays itself, almost never means the reach, the time window or the hint is too small. Change a value, measure again, and look for the middle when the first step overshoots.
- **Skill keeps speed.** In a game about speed, the landing gives back part of the fall if the player holds the direction, and the opposite key brakes instead of stopping dead.
- **The saving move is within reach.** Where a player can fall or get lost, the rope, ledge or way back is found also a little to the side. Before you make help more generous, count what it would catch by mistake.
- **What is taken away stays away for a moment.** A dropped prize flies out of reach of the one who lost it and lands where others can get it, never where it is dangerous or hidden.
- **Write down how rules meet:** may you shoot while hanging, aim while carrying, jump while reloading? One line each with the reason. When two answers are both good, one is normal and the other a match rule.
- **The threat is somebody,** or something that behaves like somebody. A hunter with a face, a wish and habits beats a wall, a bar or a counter. In a cozy game or one against time, give the danger itself a character: the old clock groans, holds its breath and shudders before it strikes. Bring it in within the first ten seconds, harmless but startling: in the picture, or in a game of darkness as a sound that clearly comes from somewhere. Announce each attack in the world itself, for example by its shadow, and let near misses pay. The best ending explains the hunter: a reason or a joke that makes the player want to tell somebody.
- **The second round differs.** Change who, what and which light in the same place from the first repeat on, with one wish to fulfil, before you think of a second place.
- **Rewards don't get in the way.** The moment of success deserves its own picture, but a small and short one while play goes on, away from everything the player has to see. The big one comes when nothing is left to do.
- **Fair computer opponents.** They see only what is in front of them, notice late, turn at a limited speed and miss first. Protection at the start counts from the moment the player can act. Offer easy, and measure at each level how often a player who stands still gets hit. Let bots play whole rounds at each level, to see that rounds end the way you meant. Look at bots against bots as well: whom they score against, and whether they all play alike. Give them different styles and skill, and measure before and after on several maps.
- **Online, the way in is part of the game.** Test the whole path of two people from the menu on two devices: invite, join, load, countdown, first action, leaving. Joining that works technically can still feel broken. Test games that run side by side each need their own port, a time limit and a check that the right game was joined.
- **After the ending.** If they may play on, give them something that lasts: rarer things, larger orders, a record to beat.
- **Economy.** Income per minute against prices, on paper. The first upgrade within a few minutes, and something still to want at the end.
- **Saving.** When, what, a version number, what happens to time away, and what happens if the file is broken.
- **Ending and restart.** How you win, how you lose, how you start again.
- **Numbers in one place.** All tunable values in one table or asset.
- **Time.** Movement and rules independent of the frame rate, with a fixed timestep for physics and simulation.
- **Devices.** Every control for every target device, readable text on the smallest screen, a frame-rate target with a named machine or phone.
- **Sound.** Even a small game needs effects for the main actions, a quiet background and a volume control.

## Make it look intended

If the brief says that it must look good, looks are a system of their own. Read `references/topics/visual-rendering.md` and give them as much thought as the rules.

- **Simple shapes, believable light.** Simplify the models, never the light, the air or the movement. Name shapes, five or six colours, the time of day and the material feel. Describe two or three real scenes or films it should remind people of, and say what to take from each.
- **Light does most of the work.** A low sun from the side or from behind the scene, never from behind the camera, because that flattens everything. Long soft shadows, a cooler fill from the sky, ambient occlusion, matching fog and sky, one tone mapping curve. Leaves, grain and petals glow when the sun is behind them (translucency). Haze and two or three layers of hills give depth.
- **Weather and time change the whole place.** A storm arrives as a front with its own light, bends and flattens what grows, and leaves puddles, dripping and clear light. A dark filter with white lines is not a storm.
- **Signs of a cheap picture,** each one a fault: trees and bushes as smooth balls, one flat colour of grass, a hard-edged cloud, plants in the same colour as the ground behind them, small white numbers on a bright background, white default arrows, every copy of a thing identical.
- **Every level, night or season has its own picture.** Its own sky, water or ground colour, light, weather and rule, so that a stranger can tell small pictures of them apart, yet all from the same hand. If one plan wins every level, the levels are the same level.
- **Compose the picture.** Decide what the usual play view shows in front, in the middle and far away. A steep camera hides sky, hills and buildings, and leaves empty grass and a hat. Tilt it until some distance shows, or bring depth into view another way: trees at the edge, long shadows, clouds passing over the ground. No large area stays empty, but keep the middle calm: if grass, hedge and trees share one green and one level of detail, the eye finds nothing.
- **The player character must stand out.** Character, threats and rewards differ from the ground in brightness, not only in colour. A dark crow on dark soil is invisible.
- **Nothing stands alone.** Ground variation, edges, scatter, contact shadows and gentle movement such as wind.
- **Effects are made of light and movement,** not of solid models: particles, trails, moving shaders, a bent picture behind heat. The object gives the shape, the effect gives the life.
  - It starts exactly at its source (muzzle, mouth, blade), begins as a point, widens and fades out softly.
  - It follows its carrier: a trail lies on the blade's real curve, a glow bends with the rope.
  - It leaves the face, the crosshair and the object itself visible.
  - **The big moment is built from this game's own idea** and has layers: a held frame, a burst from the point of contact, the material reacting (cloth tears, paint flies, leaves scatter), and an echo in the surroundings. Rings and sticks could be in any game.
  - Load and show each effect once before play, hidden, so that the first real one doesn't stall.
  - Offer less flashing.
- **Interface starts from shipped games.** Collect the same screen from three to five loved games of this kind and say what each does well. Then lay two or three versions over real pictures of your own game, with its characters, font and longest names, and let them move and be clicked. The theme shows in colour, type and one idea, while the layout stays familiar. Special effects are for rare moments. The quiet version is the normal one. Once a look is picked, every screen gets it: settings, pause, scores and lessons too.
- **Say where every asset comes from.** The player model and everything seen often are modeled for this game, by script in Blender (`references/look-and-models.md`). Free libraries give skeletons, animations, stand-ins and background: Quaternius, KayKit, Kenney and Poly Haven have CC0 (free for any use) packs, and freesound.org has CC0 sounds behind a login. If their sites can't be reached, npm packages often carry the same packs, so search there and read the licence inside. A body of balls and capsules made in code is never the fallback. Finish one asset completely, judge it in the game at real size, and only then do the others.
- **Take pictures and compare.** Judge each screenshot against the words in "How it should look" and the signs of a cheap picture. Do this in step 1, with one tree, one patch of ground and one crop, before anything is copied a hundred times.

## Where built games usually break

- A feature exists but nothing triggers it. Trigger every one in the running game.
- Running out, losing and failing have no effect. Test how each system ends.
- One enemy works and three don't. Test with one, several and too many.
- Menus overlap or get cut off. Look at every screen in at least two sizes and one between them, with the longest numbers it can show.
- A lesson asks for something the present state forbids, and the player is stuck. Each lesson sets up what it needs, asks only for what works right now, and changes its hint when the player struggles. Let a scripted player finish every lesson within a time limit.
- A hint stays on screen after the player has understood it, or covers what it points at.
- A repair breaks something older. Check the earlier rules again.
