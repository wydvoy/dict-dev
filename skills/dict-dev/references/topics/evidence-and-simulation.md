# Evidence and simulation

**Use when** the output is a number, a forecast, a model, a recommendation or a claim that someone will act on: analytics, science, finance, engineering, research tools.
**Dictionary:** scientific-computing/simulation-engineering, scientific-computing/numerical-methods, scientific-computing/scientific-data, scientific-computing/precision-performance, data-ai/ml-fundamentals, data-ai/data-engineering

## Thin and built out

| | Thin version | Built-out version |
|---|---|---|
| Result | One number | A number with unit, range, source and date |
| Method | Hidden | Visible: assumptions, inputs and steps can be opened and changed |
| Validity | It runs | Compared with known cases, with the range in which it holds |
| Repeat | Differs each time | Same inputs and version give the same result, years later |
| Use | A dashboard | The decision it supports, and what would change that decision |
| Doubt | Not mentioned | Sensitivity: which inputs matter most and how wrong they could be |

## Practices

- Start from the decision. Write which result would lead to which action before computing anything.
- Go to the rawest source available, such as instrument files, transactions or original documents, not the summary of a summary.
- Verify (do we solve the equations correctly?) and validate (are they the right equations?) as two separate jobs.
- Keep code, data version, parameters and environment with each result.
- List what else could have produced the number, and rule each one out.
- Show uncertainty in a form people read correctly, such as "7 of 10 similar cases".

## Same problem in other fields

- Weather forecasting: many runs with slightly different starts, and honest probabilities checked afterwards.
- Court evidence: a chain that shows who had it and what was done to it.
- Navigation: estimate, measure, correct, and always draw the circle of uncertainty.
- Game balance: simulate thousands of matches to find the dominant strategy before players do.

## Settle by prototype

Whether the method finds the right answer where the answer is known. Run it on a case with a known result, and on one where it should find nothing.

## Proof

- Results against an analytical solution, a published benchmark or a later observed outcome.
- Someone else repeats the result from the stored package on another machine.
- The effect of changing each main assumption by 10 percent.
