# Judge a game like the people who do it for a living

Studios don't ask "do the tests pass?". Each lead looks at their own craft in the running game, testers watch strangers play, and an outside reviewer predicts what critics will write. This guide does the same. Passing tests only shows that a game runs: in measured comparisons, scores from checklists hardly followed what people thought, and polishing a game to please a checklist made people like it less.

In a game without a character, "player character" and "player model" mean whatever the player controls and looks at most: the ship, the car, the board, the piece in hand. Leave out what then has no meaning, and don't score it.

## Rules

- **Know what the judge knows.** Helpers may get the conversation as background, including what the owner said about the game. Ask a fresh one first to list every opinion about the game that it can see. If it lists some, it is a second pair of eyes and not a blind judge, so say that when you report. To find out whether it really looks, give it a renamed build with one known fault swapped: repeating the opinion then gives the wrong answer.
- **The judge did not build it.** Give the judge the game, the promise made to the player and this guide. Never the builder's report, earlier scores or a list of what was repaired. If you can start two agents, one plays and records, the other judges the recording and may ask for more.
- **Evidence, then faults, then numbers.** Every fault names the strip, picture or steps that show it. Every praise too.
- **Watch it move.** Anything that moves is judged from consecutive frames, never from one still.
- **What you could not see, hear or feel is "not judged".** It is never counted as good. Say which real device or person is needed.
- **First judge the game against what it wants to be, then against released games.** Keep your own taste apart and call it taste.
- **Never soften.** No "for a small game", "for a prototype" or "for one session". A player doesn't know how it was made.
- **The owner's word beats yours.** If the owner names a fault that you missed, add the check that would have caught it, and judge again with it.

## Before you play

1. Write the promise in one sentence: who am I, what do I do, how should it feel?
2. Name three released games that a buyer would compare it with, and what each is loved for. Look at pictures or videos of them if you can.
3. Find the test access: how to stop and step the clock, start a later scene and place the camera. No way to see the player character close up is a fault of the build. Ask for it.

`node scripts/film.mjs --help` records strips of consecutive frames in a browser game. In an engine, record with its own movie or screenshot tool.

## The eight passes

Do them one after the other, each as if it were your only job.

### 1. The stranger: first ten minutes

Play with real input and running time, without reading help or code.
- Write down what you try first, second and third, and what happens. Natural attempts that do nothing are faults, also when a hint explains the right way.
- Note every moment of confusion, waiting or boredom with its time. Aim for one note a minute.
- First success within about two minutes? After ten minutes, what do you want to do next? "Nothing" is a finding.

### 2. The controls designer

Fill in this table by trying every cell. Read the player character's position before and after, not only whether a key arrived.

| | Move | Main action | Menus | Pause and leave |
|---|---|---|---|---|
| WASD and arrow keys | | | | |
| Mouse only: click where to go, click what to use | | | | |
| Touch, one thumb | | | | |
| Gamepad | | | | |
| Inside a frame of another page, after one click in the game | | | | |

- An empty cell is a fault if players of the three compared games would expect it. In a slow game seen from above, a computer player expects to click where to go.
- **Response:** something visible happens within 0.1 seconds. Input during an action is remembered, not lost.
- **Predictable:** the same input gives the same result twenty times. Try two directions at once, quick turns, releasing outside the window, and losing focus with a key held.
- **Movement:** speeding up, braking and turning suit the weight of the character. Nothing catches on corners. The camera never hides what you need. Hold each direction for ten seconds: the player character stays in the picture, slides round every obstacle and never walks on the spot.

### 3. The animator

Film each at 10 to 20 pictures a second, close up, from the side where possible:

- **Two full steps of walking and of running.** Say for each picture which foot is down. First find the foot that carries the weight: it is the one with the straighter leg, not the one that seems to stand still and not the one lower in the picture. It stays at its place in the world, so against the body it moves *backwards*. The lifted foot swings *forwards*. The other way round is a moonwalk, and it is easy to overlook because the legs do move.
- **Measure it as well** if you can read the scene: world position and height of both feet, frame by frame. Foot down: almost no movement. Foot up: faster than the body, in walking direction. If film and measurement disagree, look again. Sliding is a stop as soon as you notice it at normal size while playing, or when the loaded foot covers more than a quarter of the way the body goes.
- **Walking in each direction, start, stop, quick turn.** Does the player character face where they go? Lean, push off and settle, or slide and snap?
- **Each action:** wind-up, contact, follow-through. Does the tool touch what it changes, at the moment it changes? Do hands hold things?
- **Weight and life:** arms against legs, hips and head moving, breathing when still, hair, cloth or gear trailing. Limbs that swing evenly like a pendulum were posed by code: name the movement, it needs a real clip (`references/animation.md`).
- **Solid things are solid.** Follow the player character through every door, past every corner, up every stair, and watch hands, clothes and carried things. Nobody walks through a closed door or a painted glow, vanishes in view, or cuts into a wall or into their own body.
- **Everyone else:** animals, enemies, water, plants, doors, coins.

### 4. The character artist

Look at the player model from four sides at 500 pixels height, and once as a black shape.
- Who is this, from the shape alone? What makes them different from any other character?
- Name the shapes the body is made of. If you see bare balls, capsules, cones and tubes, it is a placeholder, however nicely it is lit, and a drawn-on face doesn't change that. A simple body with its own silhouette, real clothes and a world built from the same idea is a style, not a placeholder.
- Look for a neck, shoulders, hands, feet, a face, hair or hat with form, clothes with thickness, folds, trim, wear.
- Repeat with the three things seen most.

### 5. The art director

Take six pictures: the title, the first minute, the main action, the richest moment, bad weather or danger, a menu.
- **Name the style** in one sentence with its shapes, colors, surfaces, light and lines. Would it fit a hundred other games? Then there is no style.
- **One hand?** Player model, props, ground, effects and interface share the same shapes, amount of detail, edges and materials. List each thing that seems to come from another game.
- **Squint** (shrink to 160 pixels, then to gray). What is seen first? It has to be what the player needs.
- **Light:** direction, warm against cold, shadows that touch the feet, depth into the distance.
- **Bare spots:** large flat areas, repeated copies, hard edges of the world, things that float or cut into each other.
- **Slip a picture in** among pictures of the three compared games. What gives it away first?

### 6. The designer

- What do I decide every ten seconds, every minute, every session? Is one choice always best?
- Does it get deeper, or only bigger? Is skill rewarded?
- Do rules, story and look tell the same thing?
- When does something new arrive, and where are the gaps?

### 7. The sound and interface leads

- Every action, reward, danger and place has a sound, it varies, and music and quiet alternate. If you can't hear, list what is triggered and mark sound "not judged".
- Reading a sign at arm's length, on a phone and on a small laptop. Letters at least 12 pixels high there. Key names match what the player is using.
- Interface drawn for this game, or boxes from a web page?

### 8. The tester

Try to break it: odd sizes, turning the phone, reload in the middle, leaving and returning, everything at once, walking against every edge, a long session, slow device, no sound, reduced motion.

## The fault list

The most disturbing first. Fewer than ten in a finished game usually means that you have not looked closely, but never pad the list.

- **Stop:** no studio would release it like this. Always a stop: walking that is reversed or slides visibly, a normal way of playing on a promised device that doesn't work, walking through closed or solid things, a placeholder player model, lost progress, a dead end, nobody understands what to do.
- **Major:** a review would mention it.
- **Minor:** only noticed on second look.
- **Taste:** you would do it differently.

For each: what a player would say about it, in their words, and what a studio would do instead.

## The numbers

Score from 1 to 10, half points allowed: controls, animation, player model and other models, world and light, one clear style, main action, depth and reasons to go on, first ten minutes, interface, sound, freedom from faults.

| Score | Meaning |
|---|---|
| 2 | Broken or a sketch |
| 4 | Works, and everyone sees a prototype |
| 5 | Mediocre. Others do it better |
| 6 | Things to like, with big "buts" |
| 7 | Good. Strangers would play it for free and come back |
| 8 | Great. Strangers would pay for it |
| 9 | A favorite of its kind. It sits among the three compared games and nobody notices |
| 9.5 | One of the best of its kind this year |

Most finished games by professionals are a 7. A first build is usually a 3 to 5, and there is nothing wrong with saying so.

- **A score of 7 or more needs a sentence** that names the released game it equals in that craft, and the picture that shows it.
- **One open stop: the whole game is 5 at most. Two or more: 4 at most. The main way to move or act is dead on a promised device, even after one click in the game: 3 at most. It does not start: 2.**
- **Whole game:** work it out, don't feel it. Take the average of all judged numbers, the lowest of controls, animation, player model, world, style and main action plus one, and the cap from the stops. The smallest of the three is the number. People remember the weakest part, and an average hides it.
- **Pretty is not enough.** In reviews of 152 released games, praise for the look was as common in bad games as in loved ones. Praise for what one does again and again rose from 5% to 36%, and bugs were the top complaint of the bad ones. When you hesitate, let play decide.
- After scoring, argue the other side for a minute: what would a harsh critic write in the first paragraph? If it is true, lower the number.

## The report

1. The verdict in two sentences, as a critic would print it.
2. The number for the whole game, and the table with one line of evidence each.
3. The faults, sorted, with evidence.
4. What is really good and must survive the next round.
5. The three changes that would raise the game most. Prefer making a weak part again over adding something new.
6. What was not judged, and who or what is needed for it.

## Using it round after round

- Pass on every weak spot that a builder admits, to the owner too. "Only a concept" is no reason to stay silent.
- Use a fresh judge each round. The same one starts to see what it hopes for.
- Builders get the faults and the pictures, not the score table, so that they repair the game and not the number.
- Every few rounds, show the judge this version and the last one without saying which is newer. If the old one wins or it is hard to tell, the round was wasted: change the approach.
- Before you tell the owner a number, compare your last numbers with what the owner said. If the owner was harsher, say so and lower yours.
