# How characters move

**The rule: code never makes a pose.** No sine-wave walks, no legs or arms posed by formula, no joint angles typed into the game. Code can't think of everything a body does at once, so the result looks weightless. Every movement of a living thing is a clip on a full skeleton, from one of two sources:

- **Animated:** rig the character completely, then key the movement by hand on that skeleton, for example in Blender.
- **Recorded:** start from recorded human movement, put it on the skeleton, blend and adjust it.

Every tool is welcome in both, and they mix well: a recording with hand-keyed changes is often the best clip. Code plays the clips, blends them, and adjusts the result to the moment. This holds for every movement, also the short and rare ones: the roll, the hit, the emote, the animal in the background.

Good movement comes from clips with real weight in them, and from a system that ties the clips together. Plan both before the first character walks. List every movement the game needs, and write the source of its clip beside it.

## 1. Get the clips

- **Recorded, for people.** Weight shifts, small delays and uneven timing are in the recording already. Take one source for walking, running, starting, stopping, turning, jumping, falling, landing, dancing and fighting.
- **Where to get it:**
  | Source | Use |
  |---|---|
  | Carnegie Mellon motion library, as BVH in `una-dinosauria/cmu-mocap` on GitHub | Any engine, free, also in games that are sold. Its walks and runs need cleaning, and it is large, so download single files |
  | Epic's Game Animation Sample on Fab, over 500 clips | Only in Unreal. The best choice there for walking, running, jumping and climbing |
  | Packs by Quaternius and KayKit (CC0) | Any engine. Made by hand, short and stylised, good for small cartoon characters |
  Read the licence of the copy you download.
- **Animated, for everything a recording doesn't have:** animals, creatures, machines with limbs, and special moves such as a glide, a dive or a very fast roll.
  1. Finish the whole skeleton first (section 3), with controls for feet, hands, hips and head, and test it in the widest poses.
  2. Look at real reference, film or pictures frame by frame, and note where the weight is.
  3. Key the main poses: wind-up, contact, furthest point, recovery. Each one reads as a black shape from the player's angle.
  4. Then the poses between them, then timing: slow into a pose, fast through the action. Hips lead, chest, arms and head follow a little later, coat and hair last.
  5. A foot on the ground stays still in the world. The hand touches the thing at the moment it changes.
  6. Choose per hand and per clip how it is controlled: by joint angles when it swings freely, by place and direction of the fingers when it holds or pushes something. A held thing hangs from the hands, not the hands from the thing.
  7. Film it, name the weakest frame, repair it. Several rounds per clip are normal.
  Keying by script in Blender is fine when a person or agent decides each pose from the reference and looks at every one. A formula that swings the limbs is not animation.
- **Animals and creatures** get joints for everything that shows feeling or takes weight: tail, toes, eyelids, jaw, crest, feather groups. In flight the body rises as the wings push down, and the neck keeps the head calm. Strokes of different strength share one clock, so they blend.
- **A gesture that is read from far away** is usually clearer keyed, with the recording beside it as reference. If a pack, a wing or a coat hides the body, put the movement into the arms and legs that reach past its outline.
- **Standing still is a clip too:** breath, a look around, a shift of weight.
- **Code only adjusts a clip,** by small amounts and as the last step: feet onto uneven ground, a hand onto a rope or handle, the head toward a target, a lean into the curve, coats and hair on springs. Switch the adjustment off to check: the clip alone must already look right.
- **Clean each clip before it goes in:** feet stay planted, knees bend the right way, hands stay out of the body, shoulders are loose, start and end of a loop match in pose and speed. Fingers and head move too. A dance with frozen hands and a fixed stare looks eerie.

## 2. Tie the clips together

1. **States:** stand, start, run, stop, turn, jump, rise, fall, land, plus what this game adds, such as swing, climb or roll. Write down which may follow which.
2. **Every change carries on from the present pose and its speed** (in the dictionary: inertialization. Unreal has it built in, elsewhere fade the difference to the new clip out over 0.1 to 0.3 seconds). Nothing snaps, and nothing goes back to a neutral pose first.
3. **Running blends by speed and direction,** with own clips for sideways and backwards. All clips in a blend share the same step phase.
4. **Read stride length and number of steps from the clip itself.** Playback speed is ground speed divided by the clip's own speed, between 0.8 and 1.3. Outside that, change the clip. A player character that is faster than any person needs a longer stride instead: shorten only the time on the ground, and move the standing foot back at exactly ground speed, also just before it lands and just after it leaves.
5. **Layers on top:** aiming and holding work on the upper body while the legs go on. Then feet and hands are adjusted to the world, last of all cloth.
6. **The drawn body follows, the controls lead.** Controls and collision react at once. The head looks first, the body leans, clothes swing after. `assets/turn.js` shows it.
7. **Whatever appears on the body is held by the body.** A parachute hangs from two hands and snaps open, a tool leaves a holster. Nothing pops up beside the player character.
8. **Moves against the world run by distance, not by time.** A climb or a vault takes its frame from how far the hands are from the edge, so it fits walls of every height.
9. **A move that ends has a short leaving clip** laid over the next movement. If it can be cut short, limit how fast the next stage may come in.
10. **Being hit moves the whole body** in the direction of the hit, with head and limbs whipping after.

## 3. A skeleton that can do it

- Animals and creatures have what their body has: a tail of 6 to 10 joints, ears, toes, a jaw, wings with groups of feathers.
- Every finger has its own bones, with the first joint at the knuckle and the last inside the fingertip, fitted to each character's own hand.
- A twist bone in the lower arm keeps wrists round. A hard glove or bracelet follows one bone only.
- Long coats, capes and aprons get their own chains: about 8 chains of 3 joints for a coat, 5 of 4 for a cape. Something moves cloth once, either bones or the material, never both.
- At the armpit and hip, spread the bend over a wide area. Test arms straight up, arms wide, a deep crouch and the widest step before clothes or variants are made.
- Address bones by name, not by number, because an import can change the order.

## 4. In a browser game

- When size matters, convert the clips once, outside the game, into a small format of your own: hip, spine, head, arms, and the feet relative to the ground. A run, a leap and a landing fit into some ten kilobytes.
- Keep the feet of the clip exactly where the clip has them: correct the legs toward the recorded foot, for the ball of the foot and not the ankle, two or three times, because a real skeleton is never quite straight.
- Judge at the player's distance and angle. Twist and sway of a real recording disappear when the player character is small, so make them up to twice as strong.
- A very short, very fast move, such as a roll in under half a second, needs its own clip, keyed for that length with a clear, compact shape. Speeding up a long recording blurs it.
- glTF carries the skeleton and its clips from Blender into the game, and three.js plays and blends them with AnimationMixer.

## 5. Look before you show it

Look at each clip alone first, without any adjustment: `scripts/model-sheet.py model.glb --clip Run` films it from the side and the front, and in the game a small viewer shows it from behind and at the player's distance. For each clip, print the fastest joint turn per picture and how far a planted foot slides: the highest numbers show where it snaps. When a clip makes the body reach wider or higher, also update the camera, the collision and everything else that knows the body's size.

Film every clip and every change between two states at play distance and close up, and go through the frames: sliding feet, reversed steps, knees, hands in the body, stiff shoulders, a jump at the loop, cloth against legs. In a browser game also run `node scripts/feel-check.cjs <folder> walk`. Then see it in the real game with everything on top: carrying, aiming, turning, landing. In an online game look at **another** player's character as well, because its movement arrives over the network, and measure the cost with a full round.

A dance or an emote shown in the menu is seen by everybody, so it gets the same care as running.
