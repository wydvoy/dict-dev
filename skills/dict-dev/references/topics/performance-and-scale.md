# Performance and scale

**Use when** there is a frame rate, a response time, a battery, a cloud bill or a growing amount of data or users.
**Dictionary:** global/performance-optimization, game-development/optimization-profiling, game-development/production-runtime, console-development/hardware-budgets, databases-data/query-performance, scientific-computing/precision-performance

## Thin and built out

| | Thin version | Built-out version |
|---|---|---|
| Goal | "Should run well" | A budget per frame, request or job, split between subsystems, on a named slowest device |
| Measure | Average on the developer's machine | Percentiles and worst cases on real hardware, after 30 minutes of use |
| Growth | Works with test data | Behaviour stated at 10 and 100 times the expected load, and what breaks first |
| Overload | Everything slows down | A chosen order in which quality or features are reduced |
| Upkeep | A clean-up before release | A regression gate on every change |

## Practices

- Set the budget before the design, because it decides the design. State the resource that will run out first: CPU, GPU, memory bandwidth, network, disk or money.
- Find the limiter by measurement. Before accepting a number, explain why it is not twice as good.
- Prefer doing less work: cull, cache, batch, approximate, do it later, do it once.
- Arrange data by how it is read most often.
- Spread heavy work over time, and make the spikes visible. People notice the worst frame, not the average one.
- Plan for the sustained state: heat, full caches, fragmented memory, a database after three years.
- Record what was traded for speed, so nobody undoes it by accident.
- The first start chooses settings that fit the machine. The best preset is a choice, not the default.
- Measure in a visible window in the foreground, without the screen's limit or at a higher resolution, because a limited run hides the real cost. Use fixed cameras in the heaviest scenes, switch off one thing at a time and repeat each run.
- In play, limit the frame rate to what the screen shows. It evens out the frames and can halve the load.

## Same problem in other fields

- Level of detail: thumbnails, previews and full files; summaries before full reports.
- Culling: do not compute, load or notify about what nobody is looking at.
- Frame pacing: steady delivery beats a high average, also for video, deliveries and release schedules.
- Hospital triage: a defined order for overload, decided before it happens.

## Settle by prototype

The riskiest budget. Build the heaviest scene, query or job first with fake content at full size, and measure it on the slowest target.

## Proof

- p50, p95, p99 and maximum for the main operations, with run count, spread and hardware named.
- A profile that shows what limits the result.
- A soak test of several hours with stable memory and timing.
- The load at which it fails, and how it fails.
