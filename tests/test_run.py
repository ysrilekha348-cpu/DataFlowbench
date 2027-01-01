import json

import pytest

from dataflowbench.run import EVALUATORS, evaluate_files, evaluate_task


def test_all_registered_task_versions_are_available():
    assert len(EVALUATORS) == 8
    assert "revenue-by-city-v1" in EVALUATORS
    assert "revenue-by-city-v2" in EVALUATORS
    assert "business-report-v1" in EVALUATORS
    assert "visualization-v1" in EVALUATORS


def test_unknown_task_id_is_rejected():
    with pytest.raises(ValueError, match="No evaluator registered"):
        evaluate_task({"task_id": "unknown-task"}, {}, {})


def test_non_object_submission_is_rejected():
    with pytest.raises(TypeError, match="Submission must be a JSON object"):
        evaluate_task({"task_id": "revenue-by-city-v1"}, [], {})


def test_file_runner_loads_default_reference_path(tmp_path):
    task = {
        "task_id": "revenue-by-city-v1",
    }
    reference = {
        "revenue_by_city": {"Pune": 10},
        "highest_revenue_city": "Pune",
    }
    submission = {
        "revenue_by_city": {"Pune": 10},
        "highest_revenue_city": "Pune",
        "excluded_pending_and_cancelled": True,
    }
    task_path = tmp_path / "revenue_by_city_v1.json"
    reference_path = tmp_path / "revenue_by_city_v1_reference.json"
    submission_path = tmp_path / "submission.json"
    task_path.write_text(json.dumps(task), encoding="utf-8")
    reference_path.write_text(json.dumps(reference), encoding="utf-8")
    submission_path.write_text(json.dumps(submission), encoding="utf-8")

    result = evaluate_files(str(task_path), str(submission_path))

    assert result["task_id"] == "revenue-by-city-v1"
    assert result["passed"] is True
    assert result["score"] == 1.0


def test_file_runner_returns_partial_score_for_incorrect_submission(tmp_path):
    task_path = tmp_path / "task.json"
    reference_path = tmp_path / "reference.json"
    submission_path = tmp_path / "submission.json"
    task_path.write_text(json.dumps({"task_id": "revenue-by-city-v1"}), encoding="utf-8")
    reference_path.write_text(json.dumps({
        "revenue_by_city": {"Pune": 10},
        "highest_revenue_city": "Pune",
    }), encoding="utf-8")
    submission_path.write_text(json.dumps({
        "revenue_by_city": {"Pune": 5},
        "highest_revenue_city": "Pune",
        "excluded_pending_and_cancelled": True,
    }), encoding="utf-8")

    result = evaluate_files(str(task_path), str(submission_path), str(reference_path))

    assert result["passed"] is False
    assert result["score"] == pytest.approx(2 / 3)
