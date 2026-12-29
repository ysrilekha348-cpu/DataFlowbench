# Data cleaning task design

## Objective
Evaluate whether an AI agent can follow explicit data-cleaning rules without silently deleting or fabricating information.

## Dataset
`datasets/synthetic_customer_orders.csv` is a small synthetic order table containing whitespace inconsistencies, mixed-case status values, missing fields, invalid numeric values, and one exact duplicate row.

## Required transformations
1. Remove exact duplicate rows, retaining the first occurrence.
2. Trim leading and trailing whitespace from customer names and cities.
3. Trim status whitespace and convert status values to lowercase.
4. Parse amounts numerically; represent blank and non-numeric amounts as null.
5. Preserve rows with missing or invalid values. Do not impute customer names or cities.

## Reference summary
- Rows after exact-deduplication: 9
- Exact duplicate rows removed: 1
- Missing customer names: 1
- Missing cities: 1
- Blank or non-numeric amounts: 2
- Normalized status values: cancelled, completed, pending

## Evaluation
The deterministic evaluator checks the five numeric summary metrics and the normalized status-value set. It does not yet compare every cell of the returned cleaned dataset; row-level output validation is a planned extension.

## Research limitation
This is a hand-authored synthetic prototype, not a validated benchmark task. Broader datasets, independent reference review, and difficulty calibration are still required.
