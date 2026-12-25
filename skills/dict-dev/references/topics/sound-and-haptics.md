# Sound and haptics

**Use when** the thing makes or records sound, vibrates, speaks, or must be usable without looking at it.
**Dictionary:** game-development/audio, game-development/game-feel, media-streaming/capture-production, media-streaming/realtime-communication

## Thin and built out

| | Thin version | Built-out version |
|---|---|---|
| Events | One sound per event | Variation in sample, pitch and level, so the fiftieth time is not tiring |
| Space | Stereo volume | Position, distance curve, occlusion and room sound that match what is seen |
| Mix | Everything plays | Priorities, ducking and a limit on voices, so the important sound is always heard |
| Music | A loop | Layers or segments that follow the situation and change on the beat |
| Silence | Accidental | Planned, because contrast makes the loud moment work |
| Access | Sound only | Every message also exists as text, picture or vibration |

## Practices

- List what a person must be able to tell with their eyes closed. Those sounds get priority in the mix.
- Give each family of events its own frequency range and length, so several can sound at once.
- Tie sound to the same parameters that drive the picture: speed, load, distance, health, urgency.
- Set loudness targets and test on phone speakers, headphones and a television.
- Design vibration as its own language with few, clearly different patterns.

## Same problem in other fields

- Hospital alarms: too many equal alarms mean none is heard. Rank them and let urgent ones silence the others.
- Car engineering: door and indicator sounds are tuned to signal quality and state.
- Trading floors and control rooms use background sound that changes with load, so people notice change without looking.

## Settle by prototype

The music system and the mix priorities. Record ten minutes of a busy situation and let someone name the events from sound alone.

## Proof

- A listener names the main events with the screen off.
- Measured loudness and peak level in the busiest scene.
- A run with sound muted and another with vibration off, with no message lost.
