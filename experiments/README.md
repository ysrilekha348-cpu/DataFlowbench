# Experiments

This folder is reserved for raw AI-agent submissions, run metadata, and scored outputs.

## Suggested structure

```text
experiments/
  README.md
  runs/
    <experiment-id>/
      metadata.json
      <agent-name>/
        <task-id>/
          submission.json
          score.json
```

Keep the original agent response unchanged in `submission.json`. Store evaluator output separately in `score.json`. Record model/version, prompt version, dataset version, tool access, generation settings, latency, cost, and errors in metadata.

See [the AI agent evaluation protocol](../docs/agent-evaluation-protocol.md) before collecting results.

No agent results are included yet. Do not populate this directory with fabricated scores or example results that could be mistaken for real experiments.
