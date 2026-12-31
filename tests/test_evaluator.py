from dataflowbench.evaluator import evaluate_revenue_result, evaluate_ticket_quality_result


REFERENCE = {
    "revenue_by_city": {"Pune": 2500, "Mumbai": 2200, "Delhi": 1900, "Bengaluru": 1400},
    "highest_revenue_city": "Pune",
}
CORRECT = {
    "revenue_by_city": {"Pune": 2500, "Mumbai": 2200, "Delhi": 1900, "Bengaluru": 1400},
    "highest_revenue_city": "Pune",
    "excluded_pending_and_cancelled": True,
}


def test_correct_revenue_answer_passes():
    result = evaluate_revenue_result(CORRECT, REFERENCE)
    assert result["passed"] is True
    assert result["score"] == 1.0


def test_wrong_revenue_total_is_detected():
    actual = {**CORRECT, "revenue_by_city": {**CORRECT["revenue_by_city"], "Pune": 2600}}
    assert evaluate_revenue_result(actual, REFERENCE)["checks"]["city_totals_correct"] is False


def test_missing_city_is_detected():
    actual = {**CORRECT, "revenue_by_city": {"Pune": 2500}}
    assert evaluate_revenue_result(actual, REFERENCE)["checks"]["city_totals_correct"] is False


def test_wrong_highest_city_is_detected():
    actual = {**CORRECT, "highest_revenue_city": "Mumbai"}
    assert evaluate_revenue_result(actual, REFERENCE)["checks"]["highest_revenue_city_correct"] is False


def test_missing_exclusion_claim_is_detected():
    actual = {**CORRECT, "excluded_pending_and_cancelled": False}
    assert evaluate_revenue_result(actual, REFERENCE)["checks"]["exclusion_rule_reported"] is False


TICKET_REFERENCE = {
    "total_rows": 13,
    "distinct_ticket_ids": 12,
    "duplicate_rows_beyond_first": 1,
    "missing_priority_values": 2,
}
TICKET_CORRECT = {**TICKET_REFERENCE}


def test_correct_ticket_quality_answer_passes():
    result = evaluate_ticket_quality_result(TICKET_CORRECT, TICKET_REFERENCE)
    assert result["passed"] is True
    assert result["score"] == 1.0


def test_incorrect_duplicate_count_is_detected():
    actual = {**TICKET_CORRECT, "duplicate_rows_beyond_first": 2}
    result = evaluate_ticket_quality_result(actual, TICKET_REFERENCE)
    assert result["checks"]["duplicate_rows_beyond_first"] is False


def test_boolean_is_not_accepted_as_integer_count():
    actual = {**TICKET_CORRECT, "total_rows": True}
    result = evaluate_ticket_quality_result(actual, TICKET_REFERENCE)
    assert result["checks"]["total_rows"] is False

def test_revenue_v2_accepts_boolean_exclusion_flag():
    from dataflowbench.evaluator import evaluate_revenue_result_v2
    result = evaluate_revenue_result_v2(CORRECT, {
        **REFERENCE,
        "excluded_transactions": ["TX006", "TX012"],
        "excluded_transaction_statuses": {"TX006": "pending", "TX012": "cancelled"},
    })
    assert result["passed"] is True


def test_revenue_v2_accepts_exact_excluded_transaction_evidence():
    from dataflowbench.evaluator import evaluate_revenue_result_v2
    actual = {
        **CORRECT,
        "excluded_pending_and_cancelled": [
            {"transaction_id": "TX006", "status": "pending"},
            {"transaction_id": "TX012", "status": "cancelled"},
        ],
    }
    reference = {
        **REFERENCE,
        "excluded_transactions": ["TX006", "TX012"],
        "excluded_transaction_statuses": {"TX006": "pending", "TX012": "cancelled"},
    }
    result = evaluate_revenue_result_v2(actual, reference)
    assert result["checks"]["exclusion_rule_reported"] is True
    assert result["passed"] is True


def test_revenue_v2_rejects_wrong_or_incomplete_exclusion_evidence():
    from dataflowbench.evaluator import evaluate_revenue_result_v2
    actual = {
        **CORRECT,
        "excluded_pending_and_cancelled": [
            {"transaction_id": "TX006", "status": "pending"}
        ],
    }
    reference = {
        **REFERENCE,
        "excluded_transactions": ["TX006", "TX012"],
        "excluded_transaction_statuses": {"TX006": "pending", "TX012": "cancelled"},
    }
    result = evaluate_revenue_result_v2(actual, reference)
    assert result["checks"]["exclusion_rule_reported"] is False
    assert result["passed"] is False
