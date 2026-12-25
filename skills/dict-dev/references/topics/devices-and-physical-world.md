# Devices and physical world

**Use when** sensors, motors, machines, robots, wearables, cameras, kiosks or any hardware are part of the idea, or it is used in a workshop, a car or outdoors.
**Dictionary:** embedded-hardware/firmware-rtos, embedded-hardware/electronics, embedded-hardware/fault-reliability, embedded-hardware/industrial-iot, robotics/sensors-actuators, robotics/control-systems, robotics/autonomy-safety

## Thin and built out

| | Thin version | Built-out version |
|---|---|---|
| Readings | The raw value | Calibrated, filtered, with units, time and confidence, and a rule for a dead sensor |
| Control | On and off | A control loop with limits, ramps and defined behaviour when a command is lost |
| Failure | Stops | A safe state for every fault, reached without software if people could be hurt |
| Power | Always there | Start after power loss, low battery, brownout, years on a coin cell |
| Place | A desk | Gloves, sunlight, noise, dust, cold, no network |
| Life | Shipped once | Provisioning, remote update with fallback, spare parts, end of life |

## Practices

- Write the safe state first, then everything that leads into it.
- Budget energy, memory, bandwidth and time per cycle as strictly as money.
- Treat every sensor as wrong sometimes. Compare sources, check plausibility, show uncertainty.
- Separate what must react within milliseconds from what may take seconds, and run them apart.
- Simulate the device so most of the work needs no hardware, and check the simulation against a real recording.
- Design installation, cleaning, repair and replacement as user tasks.

## Same problem in other fields

- Input dead zones and response curves in game controllers are the same problem as noisy analogue sensors.
- Aircraft: three independent sensors and a vote, because two can only disagree.
- Dead reckoning: carry on from the last known state, and show growing uncertainty.
- Kitchen appliances: the most used control is found by touch, without looking.

## Settle by prototype

The noisiest measurement and the slowest response. Record real data for a day in the real place before choosing filters and limits.

## Proof

- A recording of real readings next to a reference instrument.
- Each fault caused on purpose: cable pulled, sensor covered, power cut, network gone.
- A run of several days without a person touching it.
