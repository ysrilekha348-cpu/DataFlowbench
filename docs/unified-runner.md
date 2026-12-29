# Unified benchmark runner

## Purpose
The unified runner provides one consistent entry point for scoring structured submissions across all seven current illustrative DataFlowBench task families.

## Usage
Install the project and development dependencies:

```bash
python -m pip install -e ".[dev]"
```

Save an agent's structured JSON response to a file, then run:

```bash
python -m dataflowbench.run --task benchmark/tasks/revenue_by_city_v1.json --submission submission.json
```

By default, the runner looks for a reference file beside the task specification using the name `<task filename stem>_reference.json`. To use another reference file, pass `--reference path/to/reference.json`.

The runner prints a JSON result containing the task ID, score from 0 to 1, pass/fail status, and individual checks. It exits with code 0 when every check passes and code 1 otherwise.

## Registered task families
- Revenue by city
- Support-ticket data quality
- Revenue by category
- Data cleaning
- Exploratory analysis
- Visualization specification
- Evidence-based business reporting

## Submission contract
Each submission must be a JSON object whose keys match the corresponding task evaluator's expected output schema. The task specification and its reference JSON define the required fields.

## Limitations
The runner standardizes invocation and result formatting; it does not yet execute agent workflows, call model APIs, verify an agent's claimed internal process, or provide statistical analysis across repeated runs. Reference answers and task coverage remain illustrative and require independent validation.
