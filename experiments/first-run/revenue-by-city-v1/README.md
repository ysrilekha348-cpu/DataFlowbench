# First clean experiment: revenue by city

This is the first-run input pack for an independent AI-agent evaluation.

## Clean-run procedure
1. Start a completely new chat/session with the model being tested. Do not reuse a conversation that has seen reference JSON or expected answers.
2. Open `prompt.md` and give the full prompt to the agent.
3. Save the agent's exact JSON response unchanged as `submission.json`. Do not correct its calculations or formatting manually.
4. Evaluate that file using the task's reference file with the DataFlowBench runner.
5. Save the runner output separately as `score.json`.
6. Complete the metadata template and record the exact model/version and date. If a model version is not exposed, write `not disclosed`; do not guess.

## Contamination warning
The assistant preparing this pack inspected the task reference while reviewing the repository. Therefore, any answer generated in this same conversation must NOT be counted as an independent benchmark run. Use a fresh session that has only the prompt and dataset.

## Run command
From the repository root:

```bash
python -m dataflowbench.run --task benchmark/tasks/revenue_by_city_v1.json --submission experiments/first-run/revenue-by-city-v1/submission.json
```

The runner will automatically locate the matching reference JSON beside the task specification.

No results are included in this folder until a clean independent run has been performed.
