# Three-model pilot comparison plan

## Status
Protocol prepared; data collection has not started. No Gemini, Claude, or ChatGPT comparison scores are reported in this document.

## Pilot scope
- Task: `revenue-by-city-v1`
- Dataset: the exact CSV embedded in `experiments/first-run/revenue-by-city-v1/prompt.md`
- Output contract: `experiments/first-run/revenue-by-city-v1/submission.schema.json`
- Evaluator: the repository's revenue-by-city evaluator and reference answer
- Candidate systems: ChatGPT, Google Gemini, and Anthropic Claude

This is a narrow pilot, not a full evaluation of all seven task families.

## Controlled procedure
1. Use a fresh conversation for each model and each run.
2. Paste the exact same prompt text and dataset bytes. Do not add model-specific hints.
3. Use the same output-only instruction and request one final answer.
4. Do not provide reference answers, expected city totals, or previous model responses.
5. Save the complete raw response exactly as returned. Do not correct JSON or calculations.
6. Record provider, exact model/version shown in the product, access date/time, settings, tools enabled, retries, latency, and any errors. Use `unknown` rather than guessing unavailable metadata.
7. Score each raw response with the same evaluator. If parsing fails, record a format failure; preserve the raw response.
8. Repeat each model at least three times before making claims about consistency. Keep individual runs, not just averages.

## Important contamination note
A ChatGPT answer generated in a conversation where the reference values or a previous answer were already disclosed is not an independent blind run. The earlier answer in this project is a sanity check only and must not be included in the model-comparison score table.

## Scoring
Use the task's existing checks. Report:
- exact score and number of checks passed;
- JSON/format validity;
- per-check failures;
- completion status;
- model/version and run identifier.

Do not infer model superiority from one run. For repeated runs, report mean score, pass rate, and score variability. With only one task, describe findings as a pilot on this task, not general model capability.

## Next expansion
After the pilot procedure is verified, repeat the controlled setup across the remaining task families. Keep task-level results separate and document any task-specific prompt differences.
