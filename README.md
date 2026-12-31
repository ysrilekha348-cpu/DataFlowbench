# DataFlowBench

**A reproducible benchmark for evaluating AI agents on end-to-end data-analysis workflows.**

## Motivation
AI systems can produce plausible summaries and charts while making mistakes in data cleaning, calculations, or interpretation. DataFlowBench is an early research project exploring how to evaluate whether agents complete multi-step data-analysis tasks correctly, reproducibly, and transparently.

## Working research question
How can a transparent, artifact-based evaluation protocol measure correctness, data integrity, and evidence traceability across structured business-analytics workflows, and what failures are missed when evaluation considers only final answers?

This is a provisional research direction, not an established novelty claim. See [related work and research positioning](docs/related-work-and-research-positioning.md) for the preliminary literature review and limitations.

## Planned task families
- Dataset understanding and profiling
- Data cleaning and transformation
- Exploratory analysis and statistical reasoning
- Visualization selection and construction
- Reporting and evidence-based communication

## Evaluation dimensions
- **Correctness:** Are calculations and conclusions correct?
- **Completeness:** Are all required task components addressed?
- **Data integrity:** Are records and values preserved or changed appropriately?
- **Reproducibility:** Can the workflow be rerun and its outputs checked?
- **Communication:** Are assumptions, limitations, and findings explained clearly?

## Current illustrative tasks
- `revenue-by-city-v1`: original strict-boolean exclusion contract, retained for reproducibility.\n- `revenue-by-city-v2`: clarified schema-aware exclusion evidence (boolean confirmation or complete excluded-transaction list).
- `ticket-data-quality-v1`: audit row counts, duplicate ticket IDs, and missing priority values.
- `data-cleaning-v1` and `exploratory-analysis-v1`: test data cleaning and descriptive analysis.
- `visualization-v1` and `business-report-v1`: test chart specifications and evidence-based reporting.

See [`benchmark/tasks/README.md`](benchmark/tasks/README.md) for the task catalog and current limitations.

## Repository status
This repository currently contains an initial research scaffold and illustrative examples. The benchmark tasks, scoring methodology, and evaluation protocol require further development and validation. No comparative agent results are claimed.

## Project structure
```text
benchmark/       Benchmark task specifications and reference answers
datasets/        Synthetic example datasets
benchmark/       Benchmark task specifications and reference answers
docs/            Benchmark design notes
src/             Starter scoring implementation
tests/           Basic unit tests
```

## Quick start
Requires Python 3.10 or newer.

```bash
python -m pip install -e ".[dev]"
pytest
```

## Score an agent submission
Save the agent's structured JSON response as `submission.json`, then run:

```bash
python -m dataflowbench.run --task benchmark/tasks/revenue_by_city_v1.json --submission submission.json
```

See [`docs/unified-runner.md`](docs/unified-runner.md) for all supported task families and options.

## Planned research workflow
1. Define representative data-analysis tasks and expected outputs.
2. Create datasets, task instructions, and verifiable reference answers.
3. Specify scoring rubrics and automated checks.
4. Pilot the benchmark with a small set of AI agents.
5. Analyze failure patterns, reliability, and reproducibility.
6. Publish limitations and revise the benchmark based on evidence.

## Limitations
The current repository is a starting point, not a validated benchmark. Sample content is illustrative. Reliable conclusions will require carefully curated tasks, independent checks, repeated runs, and documented experiments.

## License
To be selected before public release.

## Comparing AI agents
Before running model comparisons, follow the [AI agent evaluation protocol](docs/agent-evaluation-protocol.md). Run metadata template and storage guidance are in [`experiments/`](experiments/README.md). No cross-agent results are claimed yet. For the exact collection steps and folder layout, see the [quick-start pilot guide](experiments/QUICK_START_PILOT.md). The initial three-provider pilot and its versioned v1/v2 scoring comparison are documented in [pilot-comparison.md](experiments/runs/pilot-001/pilot-comparison.md).
