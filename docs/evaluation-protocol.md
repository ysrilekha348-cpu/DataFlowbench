# Initial evaluation protocol

## Purpose
This protocol describes how the first illustrative task can be scored. It is a starting point for developing a broader, validated evaluation methodology.

## Agent submission format
For `revenue-by-city-v1`, an agent should return a structured object with:
- `revenue_by_city`: one numeric total for every city;
- `highest_revenue_city`: the city with the largest total;
- `excluded_pending_and_cancelled`: a boolean indicating whether the stated filtering rule was followed.

## Automated checks
The starter evaluator checks whether all city totals exactly match the reference, whether the highest-revenue city is correct, and whether the agent reports applying the exclusion rule.

The score is the unweighted fraction of these three checks that pass. A fully correct response receives 1.0; a response passing two checks receives 0.667; and so on.

## Important limitation
The exclusion boolean is a reported claim, not proof of the agent's actual internal data-processing steps. A stronger evaluation should inspect executable code or intermediate outputs, independently recompute results from the input dataset, and test adversarial cases. Exact numeric comparison is appropriate for this integer-valued toy dataset but may need tolerances or decimal rules for other tasks.

## Reproducibility metadata to record in future experiments
- Agent and model name/version
- Prompt and task version
- Tool and execution environment
- Run date and configuration
- Raw response and parsed structured output
- Evaluator version and component scores
- Repeated-run results for non-deterministic agents

No agent experiment or benchmark validation is claimed at this stage.