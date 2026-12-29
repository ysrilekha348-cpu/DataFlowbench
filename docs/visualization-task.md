# Visualization task: visualization-v1

## Purpose
Evaluate whether an AI agent can translate a business question into a meaningful chart specification and calculate the values that should appear in the chart.

## Task
Using `datasets/synthetic_transactions.csv`, compare total revenue by product category. Include only rows with status `completed`. The expected chart is a bar chart with category on the x-axis and summed amount on the y-axis, sorted from highest to lowest revenue.

## Expected result
- Electronics: 4,700
- Grocery: 2,400
- Home: 900

The reference output is stored in `benchmark/tasks/visualization_v1_reference.json`.

## Scoring
The deterministic evaluator checks chart type, axis fields, aggregation, filter, sort field and direction, exact category values, and category ordering. It returns a score between 0 and 1 based on the proportion of checks passed.

## Limitations
This task evaluates the machine-readable chart specification and its data. It does not render a chart or score visual aesthetics, accessibility, color choices, axis labeling, or audience suitability. The dataset is small and synthetic; broader validation is required before treating this as a research-grade benchmark task.
