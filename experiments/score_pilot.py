"""Score collected pilot responses and create a compact CSV summary.

Expected layout:
experiments/runs/<experiment-id>/<model>/<task-id>/
    metadata.json       # optional; model/version/run_id fields
    submission.json     # raw JSON response, or response.txt for non-JSON output

The original response file is never modified.
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from dataflowbench.run import evaluate_task


def load_json(path: Path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def score_run(run_dir: Path, task: dict, reference: dict) -> dict:
    response_path = run_dir / "submission.json"
    if not response_path.exists():
        response_path = run_dir / "response.txt"

    base = {
        "model": run_dir.parent.name,
        "run_id": run_dir.name,
        "task_id": task.get("task_id", ""),
        "response_file": response_path.name if response_path.exists() else "",
    }

    metadata_path = run_dir / "metadata.json"
    metadata = load_json(metadata_path) if metadata_path.exists() else {}
    base["model"] = metadata.get("model", base["model"])
    base["model_version"] = metadata.get("model_version", "not recorded")
    base["run_id"] = metadata.get("run_id", base["run_id"])

    if not response_path.exists():
        return {**base, "status": "missing_response", "score": "", "passed": False, "checks": {}}

    try:
        submission = load_json(response_path)
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        return {
            **base, "status": "format_failure", "score": 0, "passed": False,
            "checks": {"valid_json": False, "error": str(exc)},
        }

    if not isinstance(submission, dict):
        return {
            **base, "status": "format_failure", "score": 0, "passed": False,
            "checks": {"valid_json": False, "error": "Top-level JSON value must be an object."},
        }

    result = evaluate_task(task, submission, reference)
    return {
        **base,
        "status": "scored",
        "score": result["score"],
        "passed": result["passed"],
        "checks": result["checks"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs-dir", type=Path, default=Path("experiments/runs"))
    parser.add_argument("--task", type=Path, default=Path("benchmark/tasks/revenue_by_city_v1.json"))
    parser.add_argument("--reference", type=Path)
    args = parser.parse_args()

    task = load_json(args.task)
    reference_path = args.reference or args.task.with_name(args.task.stem + "_reference.json")
    reference = load_json(reference_path)

    rows = []
    if args.runs_dir.exists():
        for response_dir in sorted(args.runs_dir.glob("*/*/*")):
            if response_dir.is_dir():
                rows.append(score_run(response_dir, task, reference))

    args.runs_dir.mkdir(parents=True, exist_ok=True)
    summary_path = args.runs_dir / "pilot-summary.csv"
    columns = ["model", "model_version", "run_id", "task_id", "status", "score", "passed", "response_file"]
    with summary_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row.get(key, "") for key in columns})

    for row in rows:
        score_path = args.runs_dir / row["model"] / row["task_id"] / row["run_id"] / "score.json"
        # The run folder is the authoritative location; create it if it exists in the scan.
        source = next((p for p in args.runs_dir.glob("*/*/*") if p.is_dir() and p.name == row["run_id"]), None)
        if source is not None:
            score_path = source / "score.json"
            score_path.write_text(json.dumps(row, indent=2, sort_keys=True) + "\\n", encoding="utf-8")

    print(json.dumps({
        "runs_found": len(rows),
        "scored": sum(row["status"] == "scored" for row in rows),
        "format_failures": sum(row["status"] == "format_failure" for row in rows),
        "missing_responses": sum(row["status"] == "missing_response" for row in rows),
        "summary_csv": str(summary_path),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
