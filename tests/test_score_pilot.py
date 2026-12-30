import json
from pathlib import Path

from experiments.score_pilot import score_run


TASK = {"task_id": "revenue-by-city-v1"}
REFERENCE = {
    "revenue_by_city": {
        "Pune": 2500,
        "Mumbai": 2200,
        "Delhi": 1900,
        "Bengaluru": 1400,
    },
    "highest_revenue_city": "Pune",
}


def test_score_run_accepts_valid_submission(tmp_path: Path):
    run_dir = tmp_path / "pilot-001" / "ChatGPT" / "revenue-by-city-v1"
    run_dir.mkdir(parents=True)
    (run_dir / "submission.json").write_text(json.dumps({
        "revenue_by_city": REFERENCE["revenue_by_city"],
        "highest_revenue_city": "Pune",
        "excluded_pending_and_cancelled": True,
    }), encoding="utf-8")
    (run_dir / "metadata.json").write_text(json.dumps({
        "model": "ChatGPT",
        "model_version": "test-version",
        "run_id": "run-01",
    }), encoding="utf-8")

    result = score_run(run_dir, TASK, REFERENCE)

    assert result["status"] == "scored"
    assert result["passed"] is True
    assert result["score"] == 1.0
    assert result["model_version"] == "test-version"


def test_score_run_records_invalid_json_as_format_failure(tmp_path: Path):
    run_dir = tmp_path / "pilot-001" / "Gemini" / "revenue-by-city-v1"
    run_dir.mkdir(parents=True)
    (run_dir / "response.txt").write_text("This is not JSON.", encoding="utf-8")

    result = score_run(run_dir, TASK, REFERENCE)

    assert result["status"] == "format_failure"
    assert result["score"] == 0
    assert result["checks"]["valid_json"] is False


def test_score_run_records_missing_response(tmp_path: Path):
    run_dir = tmp_path / "pilot-001" / "Claude" / "revenue-by-city-v1"
    run_dir.mkdir(parents=True)

    result = score_run(run_dir, TASK, REFERENCE)

    assert result["status"] == "missing_response"
    assert result["passed"] is False
