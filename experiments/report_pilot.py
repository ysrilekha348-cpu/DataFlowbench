"""Summarize collected pilot scores without inventing missing results."""
from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path


def summarize(rows: list[dict]) -> list[dict]:
    groups: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for row in rows:
        groups[(row.get("model", "unknown"), row.get("model_version", "not recorded"))].append(row)

    summaries = []
    for (model, version), items in sorted(groups.items()):
        scored = [item for item in items if item.get("status") == "scored"]
        scores = [float(item["score"]) for item in scored if item.get("score", "") != ""]
        passed = sum(str(item.get("passed", "")).lower() == "true" for item in scored)
        summaries.append({
            "model": model,
            "model_version": version,
            "runs_total": len(items),
            "runs_scored": len(scored),
            "valid_json_runs": len(scored),
            "format_failures": sum(item.get("status") == "format_failure" for item in items),
            "missing_responses": sum(item.get("status") == "missing_response" for item in items),
            "mean_score": sum(scores) / len(scores) if scores else None,
            "full_pass_rate": passed / len(scored) if scored else None,
        })
    return summaries


def write_markdown(summaries: list[dict], output_path: Path) -> None:
    lines = [
        "# Pilot model comparison",
        "",
        "Only collected and scored runs are included. This report does not establish general model superiority.",
        "",
        "| Model | Version | Total runs | Scored | Valid JSON | Format failures | Missing | Mean score | Full-pass rate |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for item in summaries:
        mean = "Not available" if item["mean_score"] is None else f'{item["mean_score"]:.3f}'
        pass_rate = "Not available" if item["full_pass_rate"] is None else f'{item["full_pass_rate"]:.1%}'
        lines.append(
            f'| {item["model"]} | {item["model_version"]} | {item["runs_total"]} | '
            f'{item["runs_scored"]} | {item["valid_json_runs"]} | {item["format_failures"]} | '
            f'{item["missing_responses"]} | {mean} | {pass_rate} |'
        )
    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("experiments/runs/pilot-summary.csv"))
    parser.add_argument("--output", type=Path, default=Path("experiments/runs/pilot-comparison.md"))
    args = parser.parse_args()

    if not args.input.exists():
        parser.error(f"Input summary does not exist: {args.input}")

    with args.input.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    summaries = summarize(rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    write_markdown(summaries, args.output)
    print(f"Wrote {len(summaries)} model summary row(s) to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
