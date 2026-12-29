# Task expansion: category revenue analysis

## Purpose
The third illustrative task checks whether an agent can aggregate completed transaction revenue by product category, identify the leading category, and report a grand total.

## Dataset
The task reuses `datasets/synthetic_transactions.csv`. Only records with `status=completed` are included. Pending and cancelled records must be excluded.

## Reference answer
- Electronics: 4,700
- Grocery: 2,400
- Home: 900
- Highest category: Electronics
- Grand total: 8,000

## Scoring
The deterministic evaluator checks four components: category totals, highest category, grand total, and disclosure of the exclusion rule. Each component contributes 25% of the task score.

## Limitations
This task reuses the small synthetic transaction dataset already used by the city-revenue task. It adds a different grouping dimension, but does not add dataset diversity. It is an illustrative prototype, not evidence of benchmark validity or agent performance.
