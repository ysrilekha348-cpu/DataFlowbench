# Initial benchmark design

## Objective
Study how reliably AI agents perform complete data-analysis workflows, including intermediate transformations and explanations.

## Unit of evaluation
A task consists of a dataset, a natural-language instruction, required outputs, constraints, and an evaluation specification. Each task should define what counts as a correct result and which intermediate properties can be checked.

## Candidate task families
1. **Understanding:** identify schema, data types, missingness, and anomalies.
2. **Cleaning:** handle missing values, duplicates, inconsistent categories, and invalid records under explicit rules.
3. **Analysis:** compute aggregates, comparisons, trends, and statistical summaries.
4. **Visualization:** choose a suitable chart and encode the requested variables accurately.
5. **Reporting:** explain findings with evidence, assumptions, and limitations.

## Candidate evaluation dimensions
- Numerical and logical correctness
- Coverage of required subtasks
- Preservation of data and compliance with transformation rules
- Reproducibility of code and outputs
- Quality and faithfulness of written explanations

## Evaluation principles
- Use deterministic checks wherever possible.
- Separate objectively verifiable outputs from subjective communication quality.
- Record agent, model, configuration, prompt, tool access, and run metadata.
- Repeat non-deterministic runs and report variability.
- Avoid scoring unsupported claims as correct merely because they sound plausible.

## Open research questions
- Which task types best represent real-world analytical work?
- How should partial completion and error severity be scored?
- Which dimensions can be evaluated automatically, and which require human review?
- How can tasks resist data leakage and benchmark overfitting?

## Current status
This document is a design proposal. The task suite, scoring rubrics, and reliability of automated evaluators have not yet been validated.