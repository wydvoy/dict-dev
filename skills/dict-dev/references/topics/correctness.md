# Correctness

**Use when** a wrong result costs money, data, safety or trust, or when the system has concurrency, retries, long-running jobs or many states.
**Dictionary:** global/correctness-properties, global/testing-quality, databases-data/transactions-isolation, programming-languages/concurrency-models, programming-languages/type-systems, embedded-hardware/fault-reliability

## Thin and built out

| | Thin version | Built-out version |
|---|---|---|
| Rules | Implied in code | Invariants written as sentences, each with a check |
| States | Flags that can contradict each other | A state machine in which impossible states cannot be expressed |
| Retries | Run it again and hope | Every operation ends in the same state after one run, two runs or a crash in the middle |
| Progress | Assumed | Every request finishes, fails or times out, and something notices when it does not |
| Tests | Examples that pass | Properties over generated input, plus proof that each test can fail |
| Time | Local clock | One time source, defined zones, ordering that does not depend on clocks agreeing |

## Practices

- Write two lists: what must never happen (safety) and what must eventually happen (liveness). Most specifications forget the second.
- For each invariant, name the one place that enforces it.
- Check that no check is vacuously true. Break the behaviour once on purpose and watch the test fail.
- Validate at the boundary and trust types inside.
- Ask of every step: what if this runs twice, and what if the previous run stopped halfway?
- For the part where a bug costs most, use a stronger method: model checking, property-based testing, fuzzing or a second independent implementation.
- Fix the first wrong decision, not the place where the symptom appeared.

## Same problem in other fields

- Double-entry bookkeeping: every change is recorded twice, so errors show up as an imbalance.
- Railway interlocking: conflicting routes are mechanically impossible, not forbidden by a rule.
- Surgical checklists: a short pause to confirm the invariants before the step that cannot be undone.
- Fixed timestep and determinism in games: the same input gives the same result, so a bug report can be a replay file.

## Settle by prototype

Whether the state model covers reality. Model the states and transitions, run a model checker or a random walk over them, and look at the shortest path to a bad state.

## Proof

- Each invariant has a check that was seen to fail when the behaviour was broken.
- A run that kills the process at random points and ends in the correct state every time.
- A replay of a recorded session gives the same final state.
