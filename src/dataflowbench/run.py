"""Unified command-line runner for DataFlowBench task evaluators."""

import argparse
import json
from pathlib import Path
from collections.abc import Mapping

from dataflowbench.evaluator import (
    evaluate_revenue_result,\n    evaluate_revenue_result_v2,
    evaluate_ticket_quality_result,
)
from dataflowbench.category_evaluator import evaluate_category_revenue_result
from dataflowbench.cleaning_evaluator import evaluate_data_cleaning_result
from dataflowbench.exploratory_evaluator import evaluate_exploratory_analysis_result
from dataflowbench.visualization_evaluator import evaluate_visualization_result
from dataflowbench.business_report_evaluator import evaluate_business_report_result


EVALUATORS = {
    "revenue-by-city-v1": evaluate_revenue_result,\n    "revenue-by-city-v2": evaluate_revenue_result_v2,
    "ticket-data-quality-v1": evaluate_ticket_quality_result,
    "revenue-by-category-v1": evaluate_category_revenue_result,
    "data-cleaning-v1": evaluate_data_cleaning_result,
    "exploratory-analysis-v1": evaluate_exploratory_analysis_result,
    "visualization-v1": evaluate_visualization_result,
    "business-report-v1": evaluate_business_report_result,
}


def evaluate_task(task: Mapping, submission: Mapping, reference: Mapping) -> dict:
    """Select and run the evaluator registered for a task specification."""
    task_id = task.get("task_id")
    evaluator = EVALUATORS.get(task_id)
    if evaluator is None:
        raise ValueError(f"No evaluator registered for task_id: {task_id!r}")
    if not isinstance(submission, Mapping):
        raise TypeError("Submission must be a JSON object.")
    if not isinstance(reference, Mapping):
        raise TypeError("Reference answer must be a JSON object.")
    result = evaluator(submission, reference)
    return {
        "task_id": task_id,
        "score": result["score"],
        "passed": result["passed"],
        "checks": result["checks"],
    }


def evaluate_files(task_path: str, submission_path: str, reference_path: str | None = None) -> dict:
    """Load task, submission, and reference JSON files and evaluate them."""
    task_file = Path(task_path)
    submission_file = Path(submission_path)
    reference_file = (
        Path(reference_path)
        if reference_path
        else task_file.with_name(task_file.stem + "_reference.json")
    )
    with task_file.open(encoding="utf-8") as file:
        task = json.load(file)
    with submission_file.open(encoding="utf-8") as file:
        submission = json.load(file)
    with reference_file.open(encoding="utf-8") as file:
        reference = json.load(file)
    return evaluate_task(task, submission, reference)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Score a structured AI-agent submission against a DataFlowBench task."
    )
    parser.add_argument("--task", required=True, help="Path to the task specification JSON.")
    parser.add_argument("--submission", required=True, help="Path to the agent submission JSON.")
    parser.add_argument(
        "--reference",
        help="Optional reference JSON path. Defaults to <task_stem>_reference.json.",
    )
    args = parser.parse_args()
    result = evaluate_files(args.task, args.submission, args.reference)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
