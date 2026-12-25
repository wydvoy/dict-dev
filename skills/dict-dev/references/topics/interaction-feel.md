# Interaction feel

**Use when** someone operates the thing in real time: characters, vehicles, editors, drawing tools, drag and drop, scrubbing, machine controls.
**Dictionary:** game-development/game-feel, game-development/animation-rigging, global/interface-design

## Thin and built out

| | Thin version | Built-out version |
|---|---|---|
| Input | Acts on the exact frame or drops the input | Buffers early input, forgives late input, defines what happens during busy states |
| Motion | Constant speed, instant stop | Separate acceleration and deceleration curves per mode, measured in milliseconds to reach full speed |
| Impact | State changes silently | Each important event has anticipation, a contact moment and a recovery, scaled to its importance |
| Failure | Nothing happens | A refused action answers too, and says why |
| Devices | Mouse or one controller | Every device has its own dead zones, curves and forgiveness values |

## Practices

- Write the moment-to-moment action as a timeline in milliseconds: input, first visible response, contact, recovery, control returned.
- Forgive in the direction the person meant. Coyote time, jump buffering, corner correction and snapping all answer the question "what were they trying to do?"
- Put every feel value in one tunable table with a starting value and a range. Tune it in a toybox scene before building content on it.
- Layer feedback so each sense carries part of the message and any one of them can be turned off.
- Give the strongest response to the rarest event. If everything shakes, nothing reads as heavy.
- Make the curves independent of frame rate.

## Same problem in other fields

- Coyote time: a form that still accepts a submit seconds after the session expired, or a checkout that honours a price that changed mid-click.
- Input buffering: keyboard shortcuts typed while a dialog is still opening.
- Hitstop: the short hold on a confirm button that makes a payment feel deliberate.
- Aim assist: snapping, magnetic guides and enlarged hit areas on touch screens.
- Cancel windows: which steps of a running job can still be aborted, and what is already committed.

## Settle by prototype

Curve shapes, forgiveness windows, shake and hold strength. Build two or three variants on one key each, let people switch blind, and keep the one they perform better with.

## Proof

- Measured input-to-response time, in milliseconds, on the slowest supported device.
- The share of inputs that were dropped or misread in a recorded session.
- A new person performs the main action without being told how, and keeps doing it without a goal.
