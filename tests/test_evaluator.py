from dataflowbench.evaluator import evaluate_revenue_result


REFERENCE = {
    "revenue_by_city": {
        "Pune": 2500,
        "Mumbai": 2200,
        "Delhi": 1900,
        "Bengaluru": 1400,
    },
    "highest_revenue_city": "Pune",
}

CORRECT = {
    "revenue_by_city": {
        "Pune": 2500,
        "Mumbai": 2200,
        "Delhi": 1900,
        "Bengaluru": 1400,
    },
    "highest_revenue_city": "Pune",
    "excluded_pending_and_cancelled": True,
}


def test_correct_answer_passes_all_checks():
    result = evaluate_revenue_result(CORRECT, REFERENCE)
    assert result["passed"] is True
    assert result["score"] == 1.0


def test_wrong_city_total_is_detected():
    actual = {**CORRECT, "revenue_by_city": {**CORRECT["revenue_by_city"], "Pune": 2600}}
    result = evaluate_revenue_result(actual, REFERENCE)
    assert result["checks"]["city_totals_correct"] is False
    assert result["passed"] is False


def test_missing_city_is_detected():
    actual = {**CORRECT, "revenue_by_city": {"Pune": 2500}}
    result = evaluate_revenue_result(actual, REFERENCE)
    assert result["checks"]["city_totals_correct"] is False


def test_wrong_highest_city_is_detected():
    actual = {**CORRECT, "highest_revenue_city": "Mumbai"}
    result = evaluate_revenue_result(actual, REFERENCE)
    assert result["checks"]["highest_revenue_city_correct"] is False


def test_missing_exclusion_claim_is_detected():
    actual = {**CORRECT, "excluded_pending_and_cancelled": False}
    result = evaluate_revenue_result(actual, REFERENCE)
    assert result["checks"]["exclusion_rule_reported"] is False