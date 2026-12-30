import csv
import json
from pathlib import Path

from experiments import score_pilot


def test_main_writes_per_run_score_and_summary_csv(tmp_path: Path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    run_dir = tmp_path / "runs" / "pilot-001" / "ChatGPT" / "revenue-by-city-v1"
    run_dir.mkdir(parents=True)

    task_path = tmp_path / "task.json"
    task_path.write_text(json.dumps({"task_id": "revenue-by-city-v1"}), encoding="utf-8")
    reference_path = tmp_path / "task_reference.json"
    reference_path.write_text(json.dumps({"expected": True}), encoding="utf-8")

    def fake_score_run(run_dir, task, reference):
        return {
            "model": "ChatGPT",
            "model_version": "test-model",
            "run_id": "run-01",
            "task_id": task["task_id"],
            "status": "scored",
            "score": 1.0,
            "passed": True,
            "checks": {"all_checks_passed": True},
            "response_file": "submission.json",
            "_run_dir": str(run_dir),
        }

    monkeypatch.setattr(score_pilot, "score_run", fake_score_run)
    monkeypatch.setattr(
        "sys.argv",
        [
            "score_pilot.py",
            "--runs-dir",
            "runs",
            "--task",
            "task.json",
            "--reference",
            "task_reference.json",
        ],
    )

    exit_code = score_pilot.main()

    assert exit_code == 0
    score_path = run_dir / "score.json"
    assert score_path.exists()
    score_record = json.loads(score_path.read_text(encoding="utf-8"))
    assert score_record["model"] == "ChatGPT"
    assert score_record["score"] == 1.0
    assert "checks" in score_record

    summary_path = tmp_path / "runs" / "pilot-summary.csv"
    assert summary_path.exists()
    with summary_path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 1
    assert rows[0]["model"] == "ChatGPT"
    assert rows[0]["status"] == "scored"
    assert rows[0]["score"] == "1.0"
