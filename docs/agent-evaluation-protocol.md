# AI agent evaluation protocol

## Objective
Compare AI agents on the same DataFlowBench tasks using identical inputs, output contracts, and scoring rules.

## Experimental design
1. Select the task IDs from the benchmark catalog.
2. Give every agent the same task instruction and dataset bytes.
3. Use the same allowed tools, time limit, and retry policy for each agent.
4. Save each agent's final structured JSON response without manual correction.
5. Score each response with the unified DataFlowBench runner.
6. Repeat runs when measuring variability; preserve every raw response.

## Required run metadata
For every run, record:
- experiment_id and run_id
- agent name and exact model/version
- provider and access date
- task_id and dataset version or SHA-256
- system prompt and task prompt versions
- tool access and execution environment
- temperature and other generation settings, when available
- start/end time, latency, token usage, and estimated cost, when available
- raw submission path and evaluator output path
- errors, retries, and whether the run completed

Do not compare agents if their tools, datasets, prompts, or retry allowances differ without clearly labeling the comparison as non-controlled.

## Metrics
Report:
- mean task score (0 to 1)
- pass rate (fraction of runs with every check passing)
- per-task score
- per-check accuracy
- completion rate
- latency and cost when reliably measured

For repeated runs, report the number of runs and variability (for example, standard deviation). Do not treat repeated runs from one model as independent models.

## Baselines
Start with at least:
- a transparent deterministic/reference baseline, where feasible
- one general-purpose language-model agent
- a second agent or model for comparison

A deterministic baseline is a pipeline or script, not an AI agent. Label it separately. Do not describe a single model run as a robust benchmark result.

## Reporting and research integrity
- Keep raw outputs and metadata so results can be reproduced.
- Never edit an agent response before scoring; if formatting repair is needed, preserve both the original and repaired versions and report the repair.
- Report failures and missing runs, not only successful examples.
- Do not claim statistical significance without an appropriate analysis.
- Clearly state that the current tasks use small synthetic datasets and are illustrative prototypes, not yet a validated representative benchmark.

## Current status
This document defines the experiment plan only. No cross-agent experiment results are claimed by this repository yet.
