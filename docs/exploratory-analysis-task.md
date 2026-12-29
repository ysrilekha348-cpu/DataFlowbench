# Exploratory analysis task design

## Objective
Test whether an AI agent can calculate basic descriptive statistics and categorical summaries while applying a clearly specified row filter.

## Dataset and analysis scope
The task uses the synthetic transaction dataset. Numeric statistics and product-category counts use completed transactions only. Status counts use every row in the original dataset.

## Reference results
- Completed transactions: 10
- Total completed revenue: 8,000
- Mean amount: 800
- Median amount: 750
- Minimum amount: 300
- Maximum amount: 1,500
- Completed category counts: Electronics 4, Grocery 4, Home 2
- Original status counts: completed 10, pending 1, cancelled 1

## Evaluation
The evaluator checks six scalar statistics and two dictionaries of counts. Exact values are used because the dataset is small and all calculations are deterministic.

## Research limitation
This is a small synthetic prototype. It does not evaluate causal inference, uncertainty estimation, statistical significance, or robustness to noisy real-world datasets.
