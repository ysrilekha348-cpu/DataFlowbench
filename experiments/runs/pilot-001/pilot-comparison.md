# Pilot model comparison

Only collected and scored runs are included. This report does not establish general model superiority.

| Model | Version | Total runs | Scored | Valid JSON | Format failures | Missing | Mean score | Full-pass rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Claude (exact model/version not recorded) | not recorded | 1 | 1 | 1 | 0 | 0 | 0.667 | 0.0% |
| Gemini (exact model/version not recorded) | not recorded | 1 | 1 | 1 | 0 | 0 | 0.667 | 0.0% |

## Interpretation

Both collected responses returned the correct completed-revenue totals for all four cities and correctly identified Pune as the highest-revenue city. Both responses represented excluded transactions as a list, while the current evaluator requires the field `excluded_pending_and_cancelled` to be the boolean `true`. Therefore, each response passed two of the three current checks (score 0.667) and did not achieve a full pass.

This is a pilot observation from one response per provider, not evidence that the models are equivalent or that either model is generally better. Exact model versions were not recorded. Additional independent repeated runs and a broader task set are required before drawing stronger conclusions.

## Data and scoring limitations

- The raw responses are preserved in their respective `response.txt` files.
- The score reflects the current task contract, including its strict boolean requirement. The models did provide the excluded transaction details, so the failed check is a schema/contract mismatch rather than evidence that they included those transactions in revenue.
- The pilot has only one run per provider and uses a small synthetic dataset.
