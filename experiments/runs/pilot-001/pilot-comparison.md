# Pilot model comparison

Only collected and scored runs are included. This report does not establish general model superiority.

## Original task contract (v1)

| Model | Version | Runs | Mean score | Full-pass rate |
|---|---|---:|---:|---:|
| ChatGPT (exact model/version not recorded) | not recorded | 1 | 0.667 | 0.0% |
| Claude (exact model/version not recorded) | not recorded | 1 | 0.667 | 0.0% |
| Gemini (exact model/version not recorded) | not recorded | 1 | 0.667 | 0.0% |

Under v1, all three responses returned the correct completed-revenue totals and correctly identified Pune. Each represented the excluded pending/cancelled transactions as a list. The v1 evaluator required the field `excluded_pending_and_cancelled` to be exactly boolean `true`, although the task instruction only requested a "short note" that such rows were excluded. The resulting 0.667 scores are preserved in each run's original `score.json`.

## Clarified task contract (v2) — separate re-score

| Model | Runs | Mean score | Full-pass rate |
|---|---:|---:|---:|
| ChatGPT | 1 | 1.000 | 100% |
| Claude | 1 | 1.000 | 100% |
| Gemini | 1 | 1.000 | 100% |

Version 2 explicitly accepts either boolean `true` or a complete list of excluded transaction IDs with their correct statuses. All three collected responses supplied the complete excluded transaction list (TX006 pending; TX012 cancelled), so each passes all three v2 checks. Separate `score-v2.json` files preserve these re-scored results; the original v1 scores have not been overwritten.

## Interpretation and limitations

The pilot exposed a specification/evaluator alignment problem: a rigid output representation caused semantically adequate exclusion evidence to fail. Version 2 makes the accepted alternatives explicit and tests both forms, while rejecting incomplete or incorrect exclusion lists. This illustrates why benchmark instructions, schemas, and evaluators must define the same contract.

This is one run per provider on one small synthetic task. Exact model versions were not recorded. Equal scores do not establish model equivalence or general performance. Additional independent repeated runs, broader tasks, and external validation are needed before stronger conclusions.

## Reproducibility

- Original raw responses and metadata are preserved in each provider's run directory.
- Original v1 scores remain in `score.json`; v2 re-scores are in `score-v2.json`.
- The v2 task, reference, and JSON schema are in `benchmark/tasks/revenue_by_city_v2*`.
- The v1 task/evaluator and v1 pilot scores remain available for historical comparison.
