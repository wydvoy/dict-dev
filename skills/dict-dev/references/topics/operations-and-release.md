# Operations and release

**Use when** the thing runs for years, updates while in use, or somebody must know that it works and what to do when it does not.
**Dictionary:** global/ci-cd-release, global/reliability-incidents, systems-infrastructure/observability, systems-infrastructure/sre-incidents, game-development/production-runtime, game-development/camera-image

## Thin and built out

| | Thin version | Built-out version |
|---|---|---|
| Release | Upload the new version | Staged rollout, automatic stop, and a way back that has been used |
| Risky parts | All or nothing | Kill switch per feature that works without a release |
| Knowledge | Users report problems | The system reports first, with the context needed to reproduce |
| Judging | "Looks better to me" | Paired captures, blind comparison, stored baselines |
| People | Feedback form | Observed sessions with a question to answer, then telemetry to see how common it is |
| Support | Read the logs | Runbooks, an admin view and repair tools for the ten likeliest problems |

## Practices

- Decide the few numbers that say the product is healthy from the user's side. Alert on those, and look at the rest only when needed.
- Put a check for done on every step. The first things built are the build, the test run and the way to see the result.
- Reproduce before fixing, and leave behind the signal that would have shown the problem at first sight.
- Turn a mistake that happened twice into a check that makes it impossible.
- Give the people who run it a product as well: search, explain, repair, undo.
- Rehearse the bad day: a failed release, a lost region, a corrupt file, an expired certificate.

## Same problem in other fields

- Aviation: incident reports without blame, and a checklist changed after each one.
- Theatre: technical rehearsal with everything except the audience.
- Kitchens: a tasting before service, every day, by someone who did not cook it.
- Visual regression tests: the same idea works for sound, documents, prints and generated text.

## Settle by prototype

The detection of real failures. Break the running system in five ways and see which of them the monitoring reports, and how soon.

## Proof

- A release that was stopped and rolled back on purpose, timed.
- Five planned failures, each with the alert it caused.
- A problem report from a stranger that could be reproduced from the collected data alone.
