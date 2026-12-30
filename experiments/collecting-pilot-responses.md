# Collecting the first blind pilot responses

This guide is for collecting independent model outputs for `revenue-by-city-v1`.

## Important status
The benchmark protocol and evaluator are prepared, but no independent model-comparison results have been collected yet. Do not enter guessed scores or use the earlier in-thread ChatGPT answer: the expected answer was already discussed in that conversation.

## Phone-friendly collection steps

1. Open a **new chat** in the model you are testing (ChatGPT, Gemini, or Claude).
2. Open `experiments/first-run/revenue-by-city-v1/prompt.md` in this repository:
   https://github.com/ysrilekha348-cpu/DataFlowbench/blob/main/experiments/first-run/revenue-by-city-v1/prompt.md
3. Copy the complete prompt, including the CSV and required JSON structure, into the new chat.
4. Do not add hints, corrections, or the expected answer. Ask for only the required JSON.
5. Copy the model's complete response exactly as returned. Do not fix its formatting or calculations.
6. Record the exact model name/version displayed by the app and the date. If the version is not shown, write `not shown`.
7. Repeat in a separate new chat for each run. Aim for three independent runs per model.

## What to send back for evaluation

For each run, send:
- Model: ChatGPT, Gemini, or Claude
- Exact model/version shown (or `not shown`)
- Run number: 1, 2, or 3
- Complete raw response, unchanged

I can then check the response against the repository evaluator and help record the result. Do not send only a screenshot if you can copy the text.

## Fairness rules
- Use the same prompt and dataset for every model.
- Use a fresh conversation for every run.
- Do not expose the reference answer.
- Preserve invalid JSON and incorrect answers as-is; these are meaningful benchmark outcomes.
- Do not claim one model is better based on a single task or a single run.
