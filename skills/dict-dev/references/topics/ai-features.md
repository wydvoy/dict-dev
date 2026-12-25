# AI features

**Use when** a model generates, classifies, searches, recommends, speaks or acts on someone's behalf.
**Dictionary:** data-ai/agents-tools, data-ai/rag-retrieval, data-ai/evals-safety, data-ai/inference-serving, data-ai/generative-media, data-ai/model-training

## Thin and built out

| | Thin version | Built-out version |
|---|---|---|
| Shape | A chat box | The model works inside the task, on the person's real objects |
| Trust | Confident text | Sources, uncertainty, and a cheap way to check and correct |
| Mistakes | Try again | Wrong output is expected: preview, partial accept, undo, escalation to a person |
| Quality | "It looked good" | A fixed evaluation set from real cases, scored on every change |
| Action | Does or does not | Levels: suggest, do with approval, do and report, each with limits |
| Cost | Unknown | Budget per task in money and seconds, with a smaller model or plain code where that is enough |

## Practices

- Write what the product does when the model is wrong, slow, unavailable or refuses. If there is no answer, the feature is not designed yet.
- Use plain code for what plain code can do. Use the model for judgement and language.
- Build the evaluation set before tuning prompts. Include the hard, the boring and the hostile cases.
- Treat everything the model reads as data, and everything it writes as untrusted input.
- Keep what a person corrected, and use it: as examples, as tests, as rules.
- Compare against a baseline a person would accept, such as a search box or a template.
- Check every evaluation number for what else it could be measuring.

## Same problem in other fields

- Apprenticeship: more freedom after proven work, per type of task.
- Autopilot: clear display of who is in control, and a safe handover.
- Newspaper desk: the writer, the fact checker and the editor are different people. Do not let the model grade its own work alone.
- Game AI directors: steer the experience from the outside instead of making each agent smarter.

## Settle by prototype

Whether the model is good enough for the core task. Run 50 real cases by hand through the simplest prompt and read every result.

## Proof

- Scores on the fixed set, over several runs, against the baseline, with the failures listed by type.
- A recording of a wrong answer being noticed and corrected by a normal user.
- Measured cost and delay per task at p50 and p95.
