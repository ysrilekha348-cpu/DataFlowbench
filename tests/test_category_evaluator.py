from dataflowbench.category_evaluator import evaluate_category_revenue_result


REFERENCE = {
    "revenue_by_category": {"Electronics": 4700, "Grocery": 2400, "Home": 900},
    "highest_revenue_category": "Electronics",
    "total_completed_revenue": 8000,
}
CORRECT = {
    **REFERENCE,
    "excluded_pending_and_cancelled": True,
}


def test_correct_category_result_passes():
    result = evaluate_category_revenue_result(CORRECT, REFERENCE)
    assert result["passed"] is True
    assert result["score"] == 1.0


def test_wrong_category_total_is_detected():
    actual = {**CORRECT, "revenue_by_category": {**REFERENCE["revenue_by_category"], "Home": 950}}
    result = evaluate_category_revenue_result(actual, REFERENCE)
    assert result["checks"]["category_totals_correct"] is False


def test_wrong_grand_total_is_detected():
    result = evaluate_category_revenue_result({**CORRECT, "total_completed_revenue": 8100}, REFERENCE)
    assert result["checks"]["grand_total_correct"] is False


def test_missing_filter_disclosure_is_detected():
    result = evaluate_category_revenue_result({**CORRECT, "excluded_pending_and_cancelled": False}, REFERENCE)
    assert result["checks"]["exclusion_rule_reported"] is False
