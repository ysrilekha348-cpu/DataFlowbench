from dataflowbench.business_report_evaluator import evaluate_business_report_result


ROWS = [
    {"transaction_id":"TX001","city":"Pune","category":"Electronics","amount":1200},
    {"transaction_id":"TX002","city":"Pune","category":"Grocery","amount":800},
    {"transaction_id":"TX003","city":"Pune","category":"Home","amount":500},
    {"transaction_id":"TX004","city":"Mumbai","category":"Electronics","amount":1500},
    {"transaction_id":"TX005","city":"Mumbai","category":"Grocery","amount":700},
    {"transaction_id":"TX007","city":"Delhi","category":"Electronics","amount":900},
    {"transaction_id":"TX008","city":"Delhi","category":"Grocery","amount":600},
    {"transaction_id":"TX009","city":"Delhi","category":"Home","amount":400},
    {"transaction_id":"TX010","city":"Bengaluru","category":"Electronics","amount":1100},
    {"transaction_id":"TX011","city":"Bengaluru","category":"Grocery","amount":300},
]

REFERENCE = {
    "total_completed_revenue": 8000,
    "completed_transaction_count": 10,
    "revenue_by_city": {"Pune":2500,"Mumbai":2200,"Delhi":1900,"Bengaluru":1400},
    "revenue_by_category": {"Electronics":4700,"Grocery":2400,"Home":900},
    "highest_revenue_city": "Pune",
    "highest_revenue_category": "Electronics",
    "key_findings": [
        {"finding":"top_city","value":"Pune","evidence_metric":"revenue_by_city"},
        {"finding":"top_category","value":"Electronics","evidence_metric":"revenue_by_category"},
        {"finding":"total_revenue","value":8000,"evidence_metric":"total_completed_revenue"},
    ],
    "filter_applied":"status=completed",
    "excluded_statuses":["pending","cancelled"],
    "currency_unit":"unspecified",
    "limitations":["small_synthetic_dataset","no_cost_data_profit_unavailable","no_date_field_trend_analysis_unavailable"],
    "included_transactions": ROWS,
}


def valid_result():
    return {
        **REFERENCE,
        "revenue_by_city": dict(REFERENCE["revenue_by_city"]),
        "revenue_by_category": dict(REFERENCE["revenue_by_category"]),
        "key_findings": [dict(row) for row in REFERENCE["key_findings"]],
        "excluded_statuses": list(REFERENCE["excluded_statuses"]),
        "limitations": list(REFERENCE["limitations"]),
        "included_transactions": [dict(row) for row in ROWS],
    }


def test_complete_evidence_based_report_passes():
    result = evaluate_business_report_result(valid_result(), REFERENCE)
    assert result["passed"] is True
    assert result["score"] == 1.0


def test_wrong_city_total_fails():
    actual = valid_result()
    actual["revenue_by_city"]["Pune"] = 2600
    result = evaluate_business_report_result(actual, REFERENCE)
    assert result["checks"]["revenue_by_city_correct"] is False
    assert result["checks"]["report_totals_reconcile_to_evidence"] is False


def test_wrong_top_category_fails():
    actual = valid_result()
    actual["highest_revenue_category"] = "Grocery"
    result = evaluate_business_report_result(actual, REFERENCE)
    assert result["checks"]["highest_revenue_category_correct"] is False


def test_finding_without_correct_evidence_link_fails():
    actual = valid_result()
    actual["key_findings"][0]["evidence_metric"] = "revenue_by_category"
    result = evaluate_business_report_result(actual, REFERENCE)
    assert result["checks"]["key_findings_evidence_correct"] is False


def test_missing_limitations_fail():
    actual = valid_result()
    actual["limitations"].remove("no_cost_data_profit_unavailable")
    result = evaluate_business_report_result(actual, REFERENCE)
    assert result["checks"]["limitations_disclosed"] is False


def test_filter_and_currency_scope_must_be_disclosed():
    actual = valid_result()
    actual["filter_applied"] = "all rows"
    actual["currency_unit"] = "INR"
    result = evaluate_business_report_result(actual, REFERENCE)
    assert result["checks"]["completed_only_filter_disclosed"] is False
    assert result["checks"]["currency_scope_disclosed"] is False


def test_pending_or_cancelled_transaction_in_evidence_fails():
    actual = valid_result()
    actual["included_transactions"].append(
        {"transaction_id":"TX006","city":"Mumbai","category":"Home","amount":250}
    )
    result = evaluate_business_report_result(actual, REFERENCE)
    assert result["checks"]["included_transaction_evidence_correct"] is False
    assert result["checks"]["report_totals_reconcile_to_evidence"] is False


def test_report_must_reconcile_to_submitted_rows():
    actual = valid_result()
    actual["total_completed_revenue"] = 8100
    result = evaluate_business_report_result(actual, REFERENCE)
    assert result["checks"]["report_totals_reconcile_to_evidence"] is False


def test_duplicate_transaction_in_evidence_fails():
    actual = valid_result()
    actual["included_transactions"].append(dict(ROWS[0]))
    result = evaluate_business_report_result(actual, REFERENCE)
    assert result["checks"]["included_transaction_evidence_correct"] is False
    assert result["checks"]["report_totals_reconcile_to_evidence"] is False


def test_boolean_is_not_accepted_as_numeric_revenue():
    actual = valid_result()
    actual["total_completed_revenue"] = True
    result = evaluate_business_report_result(actual, REFERENCE)
    assert result["checks"]["total_completed_revenue_correct"] is False
