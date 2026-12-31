# DataFlowBench: quick-start pilot experiment

## Purpose

This guide records independent model responses for the revenue-by-city pilot. It does not contain fabricated model outputs or results.

## Task

Use the exact prompt in `experiments/first-run/revenue-by-city-v1/prompt.md` and the dataset specified there. Do not show the model the reference answer or another model's response.

## Collection protocol

For each provider (ChatGPT, Gemini, Claude):

1. Start a fresh conversation for every run.
2. Paste the same task prompt without edits.
3. Do not provide hints, corrections, or the reference answer.
4. Save the model's complete raw response unchanged.
5. Record the provider, exact model/version if visible, date, task ID, and run ID in `metadata.json`.
6. Repeat three times per provider. Treat each fresh conversation as a separate run.

Suggested directory layout:

```text
experiments/runs/
  pilot-001/
    chatgpt/
      revenue-by-city-v1/
        response.txt
        metadata.json
    gemini/
      revenue-by-city-v1/
        response.txt
        metadata.json
    claude/
      revenue-by-city-v1/
        response.txt
        metadata.json
```

Use distinct run IDs or experiment folders for repeated runs; never overwrite a raw response.

## Scoring

After collecting responses, run:

```bash
python -m pip install -e .
python experiments/score_pilot.py
python experiments/report_pilot.py
```

The scorer reads collected responses and writes per-run scores plus a CSV summary. The report generator summarizes the scored runs by model/version.

## Integrity and limitations

- Do not fill missing responses with guessed answers.
- Do not edit a model response before scoring. If a provider returns non-JSON, preserve it as-is; the scorer can record a format failure.
- Record missing runs as missing, not as zero-score model outputs.
- Keep model/version, prompt, dataset, and run metadata with the raw response.
- A small pilot is exploratory. It cannot establish general model superiority or broad benchmark validity.
- The prior manually discussed revenue-by-city answer is not an independent blind run because the correct values were already disclosed in that conversation.

## Current status

The benchmark prototype, task evaluators, automated scoring workflow, and comparison-report generator are implemented. Independent model responses have not yet been collected in this repository. Therefore, no model comparison result is claimed here.
