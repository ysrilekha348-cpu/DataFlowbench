from pathlib import Path

from experiments.report_pilot import summarize, write_markdown


def test_summarize_groups_runs_and_counts_failures():
    rows = [
        {"model": "ChatGPT", "model_version": "v1", "status": "scored", "score": "1.0", "passed": "True"},
        {"model": "ChatGPT", "model_version": "v1", "status": "scored", "score": "0.5", "passed": "False"},
        {"model": "ChatGPT", "model_version": "v1", "status": "format_failure", "score": "0", "passed": "False"},
        {"model": "Gemini", "model_version": "v2", "status": "missing_response", "score": "", "passed": "False"},
    ]

    result = summarize(rows)

    chatgpt = next(item for item in result if item["model"] == "ChatGPT")
    assert chatgpt["runs_total"] == 3
    assert chatgpt["runs_scored"] == 2
    assert chatgpt["valid_json_runs"] == 2
    assert chatgpt["format_failures"] == 1
    assert chatgpt["mean_score"] == 0.75
    assert chatgpt["full_pass_rate"] == 0.5

    gemini = next(item for item in result if item["model"] == "Gemini")
    assert gemini["runs_total"] == 1
    assert gemini["mean_score"] is None
    assert gemini["full_pass_rate"] is None


def test_write_markdown_reports_unavailable_scores(tmp_path: Path):
    output = tmp_path / "comparison.md"
    write_markdown(
        [{
            "model": "Claude",
            "model_version": "v3",
            "runs_total": 1,
            "runs_scored": 0,
            "valid_json_runs": 0,
            "format_failures": 0,
            "missing_responses": 1,
            "mean_score": None,
            "full_pass_rate": None,
        }],
        output,
    )

    report = output.read_text(encoding="utf-8")
    assert "Claude" in report
    assert "Not available" in report
    assert "does not establish general model superiority" in report
