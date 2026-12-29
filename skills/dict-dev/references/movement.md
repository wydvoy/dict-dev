# Movement and controls

For games with a player character seen from above, behind or the side. Numbers are starting values that worked, not laws. When an owner tried a heavy, a medium and an instant setting, they chose these medium ones and leaned towards heavy: weight reads as quality, as long as the first reaction is immediate. Weight belongs in the start and in big swings, never in the end of a movement: small corrections arrive within a quarter of a second, and nothing glides on after the key is released.

In a browser game on open ground start from `assets/feel.js` (movement, sliding along walls, finding a way, planned jobs, timing of actions, steps; no drawing in it) and `assets/input.js` (keyboard, mouse, touch, gamepad). In another engine, copy the rules.

1. **Two ways to move from the first step.** Direct (WASD, arrows, thumb stick, gamepad) and pointing (click or tap). Both lead to the same action code. Leave one out only if the kind of game rules it out, and say so. Jumping from the side, racing and flying are direct only, on a phone with stick and jump button.
2. **Pointing at a thing means "go there and do it".** Pointing at the ground means "go there". Holding the button keeps following the pointer. Dragging over things lines them up. A mark shows where the click landed.
3. **Direct control wins at once** and drops what was planned.
4. **Clicks find a way around things,** direct control slides along them.
5. **The first movement comes in the next picture.** 90% of top speed within 150 ms, stopped within 150 ms, turned around within 220 ms.
   **Where speed itself is the fun** (skating, swinging, racing, parkour) only the first reaction is this quick. Speed is earned and kept: landing, grazing a wall and low obstacles take little of it, and it fades slowly. Count sudden stops per minute, and repair each one that the player did not cause.
6. **Up on the keyboard is up on the screen,** also after the camera turned. Diagonals are not faster.
7. **Actions** react in the next picture, make contact after about 110 ms and free the player character after about 170 ms. Large, heavy actions may take longer if they show it.
8. **Forgive:** keep a press that came 200 ms too early, choose the target that is near and in front, outline it, and accept a tap within 44 px and a click within 30 px of it.
9. **Every action answers in four ways:** pose, a thing that moves or flies off, sound, and a number or change. A refused action answers too.
10. **Camera:** follows softly and independent of the frame rate (`1 - exp(-rate * dt)`), looks a little ahead, can be turned and zoomed. What stands between camera and player character turns see-through. Little shake, none with reduced motion.
11. **Touch:** a short tap walks or acts. The stick appears where the left thumb lands. A separate round button acts for the other thumb, at the same time.
12. **Inside another page** (itch.io, a chat, a portal) a click must give the game the keyboard. Never call `preventDefault()` on `pointerdown`, and call `window.focus()` there. Otherwise the keys are dead for players while every test on the bare page passes.
13. **Forget all keys and touches** when the window loses focus, or the player character runs on alone.
14. **Hints show the device in use** and change with it.

## Jumping, climbing and ground that moves

`assets/feel.js` and `feel-check.cjs` know neither height nor gravity. Build this part yourself, with these values to start from, for a character about one unit high.

1. **Decide height and time, and compute the rest.** For a jump of height `h` that takes `t` seconds to its top: gravity `2h / t²`, take-off speed `2h / t`. Good first values: 2 to 2.5 body heights in 0.35 to 0.4 s. Fall with 1.5 to 2 times the gravity, up to a top falling speed.
2. **Short press, short jump.** Letting go on the way up cuts the remaining speed to less than half. Near the top, half the gravity for a moment gives time to aim.
3. **Forgive:** a jump counts up to 100 ms after leaving the edge and when pressed up to 130 ms before landing. A head that touches a corner by a few pixels is pushed around it, and feet that miss a ledge by a little are lifted onto it.
4. **Steer in the air** with 60 to 80 percent of the control on the ground. Holding the direction through a landing keeps the speed.
5. **Ground that moves carries whoever stands on it.** Each step in this order: move the ground, move the character by exactly the same amount and turn, then the character's own movement, then collision. Remember the place **on** the platform, not in the world. That holds for wheels, lifts, boats and swinging beams.
6. **Jumping off takes the ground's speed along,** upwards and forwards, limited so that every planned jump still works. Say in the design which way that helps the player, and show it, because it is the fun of moving ground.
7. **Turning wheels:** the foot stands on the rim's speed at that point, `angular speed times radius`. Show where one can stand, warn before a tooth closes, and push the character to the side instead of squeezing.
8. **Climbing and hanging** begin by themselves when a hand could reach, end with jump or away, and never grab again what was just let go for 0.2 s.
9. **Seen from the side,** the camera looks ahead in the direction of movement, follows height only after a landing or when the character leaves the middle of the picture, and shows the landing before the jump.
10. **Every jump the level asks for is checked by a script** that knows these numbers: reachable with 15 percent to spare, at every position of the moving parts at which it looks reachable.

Test it with scripted presses: highest and shortest jump, too early, too late, onto and off ground that moves in each direction, standing still on it for a minute without sliding, two platforms that touch, and a slow device with 20 steps a second.

## Check

`node scripts/feel-check.cjs <folder with index.html> [keys|walk|mouse|touch|frame]` presses real inputs and measures. The game offers `window.__feel` in its test build, as described at the top of the script. It can't tell whether it is fun. Only playing can.
