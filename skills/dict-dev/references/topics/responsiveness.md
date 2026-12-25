# Responsiveness

**Use when** people wait for networks, disks, models, devices or other people, or when the connection can fail in the middle of something.
**Dictionary:** global/interface-design, web-development/web-performance, web-development/caching-cdn, databases-data/caching-layers, global/performance-optimization

## Thin and built out

| | Thin version | Built-out version |
|---|---|---|
| Waiting | A spinner for everything | A different answer for under 100 ms, under 1 s, under 10 s and longer |
| Writes | Wait for the server, then update | The expected result appears at once, with a defined rollback and message |
| Failure | An error page | The parts that still work keep working, and the person's input is never lost |
| Repeat visits | Same cost every time | Prefetching and caching for the likely next step, with a rule for when data is too old |
| Long work | Keep the window open | Progress, cancel, resume, and a notification when it is done |

## Practices

- Give every action a latency budget: time to acknowledge, time to a useful partial result, time to complete.
- For each optimistic update, write what happens when the server says no, says nothing, or says yes twice.
- List every dependency and what the product does without it. Decide which data may be stale and for how long.
- Hide loads behind something the person would do anyway.
- Debounce what people type, throttle what they drag, and never do either to the acknowledgement.
- Limit retries, spread them out and make the repeated operation idempotent.

## Same problem in other fields

- Client-side prediction in games is optimistic UI with a stricter correction rule. Borrow its idea of smoothing the correction instead of snapping.
- Restaurants bring bread: something real to start on while the slow part is prepared.
- Elevators and corridors in games hide streaming. A setup question can hide provisioning in the same way.
- Circuit breakers in electrical systems fail one room, not the building.

## Settle by prototype

Which operations are safe to show optimistically, and whether a skeleton or a delayed spinner feels shorter. Test both with the network throttled.

## Proof

- Acknowledge time and completion time at p50, p95 and p99 on a slow device and a slow network.
- A recording with the network cut in the middle of each main task, showing nothing lost.
- A list of dependencies, each switched off once, with the observed behaviour.
