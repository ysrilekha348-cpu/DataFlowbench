# Benchmark task catalog

This catalog lists the current illustrative task items. These tasks are synthetic prototypes and are not yet validated as a representative benchmark.

| Task ID | Workflow type | Dataset | Main evaluation target |
|---|---|---|---|
| `revenue-by-city-v1` | Aggregation and analysis | `datasets/synthetic_transactions.csv` | City totals, highest-revenue city, status filter reporting |
| `ticket-data-quality-v1` | Data quality audit | `datasets/synthetic_support_tickets.csv` | Row counts, distinct IDs, duplicate rows, missing priority values |

## Planned next task families
- Data cleaning under explicit transformation rules
- Exploratory analysis with numerical and categorical summaries
- Visualization choice and chart-data correctness
- Multi-step reporting with evidence and limitations

## Caution
The current tasks are small, hand-authored examples. A research-grade benchmark will require larger and more diverse datasets, independently checked references, task difficulty calibration, contamination controls, and evaluation with multiple agents.