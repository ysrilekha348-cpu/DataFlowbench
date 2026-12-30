# Scoring collected pilot responses

After saving one model response per run, score all collected runs with:

```bash
python -m pip install -e .
python experiments/score_pilot.py
```

## Folder layout

Create one folder per model run:

```text
experiments/runs/
  pilot-001/
    ChatGPT/
      revenue-by-city-v1/
        metadata.json
        submission.json
    Gemini/
      revenue-by-city-v1/
        metadata.json
        response.txt
```

Use `submission.json` when the model returned valid JSON. If the response is not valid JSON, save the complete, unchanged response as `response.txt`; the scorer will record a format failure rather than silently repairing it.

Optional `metadata.json` example:

```json
{
  "model": "ChatGPT",
  "model_version": "exact version shown in the app",
  "run_id": "run-01"
}
```

Run the scorer from the repository root:

```bash
python experiments/score_pilot.py
```

The script writes a `score.json` beside each response and a `pilot-summary.csv` in `experiments/runs/`. It never edits the original response. The CSV is a run-level record; do not treat one task or one run as evidence of general model superiority.

To score another task, pass its task file:

```bash
python experiments/score_pilot.py --task benchmark/tasks/data_cleaning_v1.json
```

The default reference is the matching `<task_stem>_reference.json` file. Use `--reference` to override it.
