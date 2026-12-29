# Benchmark task catalog

This catalog lists the current illustrative task items. These tasks are synthetic prototypes and are not yet validated as a representative benchmark.

| Task ID | Workflow type | Dataset | Main evaluation target |
|---|---|---|---|
| `revenue-by-city-v1` | Aggregation and analysis | `datasets/synthetic_transactions.csv` | City totals, highest-revenue city, status filter reporting |
| `ticket-data-quality-v1` | Data quality audit | `datasets/synthetic_support_tickets.csv` | Row counts, distinct IDs, duplicate rows, missing priority values |
| `revenue-by-category-v1` | Aggregation and analysis | `datasets/synthetic_transactions.csv` | Category totals, highest-revenue category, grand total, status filter reporting |
| `data-cleaning-v1` | Data cleaning and quality control | `datasets/synthetic_customer_orders.csv` | Exact duplicates, whitespace/status normalization, missing and invalid values |
| `exploratory-analysis-v1` | Exploratory data analysis | `datasets/synthetic_transactions.csv` | Descriptive statistics, category counts, and status distributions |
| `visualization-v1` | Visualization specification | `datasets/synthetic_transactions.csv` | Chart choice, completed-only filter, category revenue values, and sort order |
| `business-report-v1` | Evidence-based business reporting | `datasets/synthetic_transactions.csv` | Correct metrics, evidence links, scope disclosures, and limitations |

## Current coverage note
The city-revenue and category-revenue tasks reuse the same small synthetic transaction dataset. They test different grouping dimensions but do not provide independent dataset diversity.

## Unified evaluation
All seven task families are registered in the unified command-line runner. See [`docs/unified-runner.md`](../../docs/unified-runner.md) for usage.

## Caution
The current tasks are small, hand-authored examples. A research-grade benchmark will require larger and more diverse datasets, independently checked references, task difficulty calibration, contamination controls, and evaluation with multiple agents.