# Movement and controls

For games with a hero seen from above, behind or the side. Numbers are starting values that worked, not laws. When an owner tried a heavy, a medium and an instant setting, they chose these medium ones and leaned towards heavy: weight reads as quality, as long as the first reaction is immediate. Weight belongs in the start and in big swings, never in the end of a movement: small corrections arrive within a quarter of a second, and nothing glides on after the key is released.

In a browser game start from `assets/feel.js` (movement, sliding along walls, finding a way, planned jobs, timing of actions, steps; no drawing in it) and `assets/input.js` (keyboard, mouse, touch, gamepad). In another engine, copy the rules.

1. **Two ways to move from the first step.** Direct (WASD, arrows, thumb stick, gamepad) and pointing (click or tap). Both lead to the same action code. Leave one out only if the kind of game rules it out, and say so.
2. **Pointing at a thing means "go there and do it".** Pointing at the ground means "go there". Holding the button keeps following the pointer. Dragging over things lines them up. A mark shows where the click landed.
3. **Direct control wins at once** and drops what was planned.
4. **Clicks find a way around things,** direct control slides along them.
5. **The first movement comes in the next picture.** 90% of top speed within 150 ms, stopped within 150 ms, turned around within 220 ms.
   **Where speed itself is the fun** (skating, swinging, racing, parkour) only the first reaction is this quick. Speed is earned and kept: landing, grazing a wall and low obstacles take little of it, and it fades slowly. Count sudden stops per minute, and repair each one that the player did not cause.
6. **Up on the keyboard is up on the screen,** also after the camera turned. Diagonals are not faster.
7. **Actions** react in the next picture, make contact after about 110 ms and free the hero after about 170 ms. Large, heavy actions may take longer if they show it.
8. **Forgive:** keep a press that came 200 ms too early, choose the target that is near and in front, outline it, and accept a tap within 44 px and a click within 30 px of it.
9. **Every action answers in four ways:** pose, a thing that moves or flies off, sound, and a number or change. A refused action answers too.
10. **Camera:** follows softly and independent of the frame rate (`1 - exp(-rate * dt)`), looks a little ahead, can be turned and zoomed. What stands between camera and hero turns see-through. Little shake, none with reduced motion.
11. **Touch:** a short tap walks or acts. The stick appears where the left thumb lands. A separate round button acts for the other thumb, at the same time.
12. **Inside another page** (itch.io, a chat, a portal) a click must give the game the keyboard. Never call `preventDefault()` on `pointerdown`, and call `window.focus()` there. Otherwise the keys are dead for players while every test on the bare page passes.
13. **Forget all keys and touches** when the window loses focus, or the hero runs on alone.
14. **Hints show the device in use** and change with it.

**Check:** `node scripts/feel-check.cjs <folder with index.html> [keys|walk|mouse|touch|frame]` presses real inputs and measures. The game offers `window.__feel` in its test build, as described at the top of the script. It can't tell whether it is fun. Only playing can.
