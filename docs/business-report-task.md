# Business reporting task: business-report-v1

## Purpose
Evaluate whether an AI agent can turn analysis into a concise, evidence-based business report without overstating what the data supports.

## Task
Use `datasets/synthetic_transactions.csv`. Calculate completed-only revenue by city and category, total completed revenue, and completed transaction count. Identify the top city and category. Link each key finding to the metric that supports it.

## Reference findings
- Total completed revenue: 8,000 unspecified currency units
- Completed transactions: 10
- Highest-revenue city: Pune (2,500)
- Highest-revenue category: Electronics (4,700)

## Required caveats
- Pending and cancelled transactions are excluded from revenue calculations.
- Currency units are not specified in the source data.
- The dataset is small and synthetic.
- There is no cost data, so profit cannot be calculated.
- There is no date/time field, so trends over time cannot be assessed.

## Scoring
The evaluator checks numeric totals, rankings, evidence links, filtering disclosures, currency scope, and required limitations. It returns the unweighted fraction of checks passed.

## Limitations
The evaluator scores structured factual content and required caveats, not prose quality or business usefulness. Evidence links are reported by the agent and do not prove its internal reasoning. The dataset is a small synthetic prototype, not a representative real-world sample.
