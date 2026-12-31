# Pilot model comparison

Only collected and scored runs are included. This report does not establish general model superiority.

| Model | Version | Total runs | Scored | Valid JSON | Format failures | Missing | Mean score | Full-pass rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| ChatGPT (exact model/version not recorded) | not recorded | 1 | 1 | 1 | 0 | 0 | 0.667 | 0.0% |
| Claude (exact model/version not recorded) | not recorded | 1 | 1 | 1 | 0 | 0 | 0.667 | 0.0% |
| Gemini (exact model/version not recorded) | not recorded | 1 | 1 | 1 | 0 | 0 | 0.667 | 0.0% |

## Interpretation

All three collected responses returned the correct completed-revenue totals for all four cities and correctly identified Pune as the highest-revenue city. All three represented the pending and cancelled transactions as a list of excluded records. The current evaluator instead checks whether `excluded_pending_and_cancelled` is exactly the boolean `true`. Consequently, each response passed two of the three checks (score 0.667) and did not achieve a full pass.

This failure should not be interpreted as evidence that the models included pending or cancelled transactions in the revenue totals: each response reported the correct completed-only totals and identified the excluded records. It exposes a task-contract/evaluator mismatch: the task instruction asks for a "short note" that pending and cancelled rows were excluded, while the evaluator requires one exact boolean representation. The evaluator is stricter than the natural-language task specification.

A fair next step is to version the task contract and evaluator together, explicitly specifying the accepted output schema. The existing scores should remain preserved as scores under the original evaluator; any revised semantic or schema-aware scoring should be reported separately and rerun transparently.

This is a pilot observation from one response per provider, not evidence that the models are equivalent or that any model is generally better. Exact model versions were not recorded. Additional independent repeated runs and a broader task set are required before drawing stronger conclusions.

## Data and scoring limitations

- The raw responses, run metadata, and scores are preserved in each provider's run directory.
- All three responses are valid JSON. The failed check concerns the required value/representation of the exclusion field, not JSON parsing.
- The current scores use the existing evaluator unchanged. No retrospective score adjustment has been made.
- The pilot has only one run per provider and uses a small synthetic dataset.
