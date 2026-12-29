from dataflowbench.business_report_evaluator import evaluate_business_report_result


REFERENCE = {
    "total_completed_revenue": 8000,
    "completed_transaction_count": 10,
    "revenue_by_city": {
        "Pune": 2500, "Mumbai": 2200, "Delhi": 1900, "Bengaluru": 1400
    },
    "revenue_by_category": {
        "Electronics": 4700, "Grocery": 2400, "Home": 900
    },
    "highest_revenue_city": "Pune",
    "highest_revenue_category": "Electronics",
    "key_findings": [
        {"finding": "top_city", "value": "Pune", "evidence_metric": "revenue_by_city"},
        {"finding": "top_category", "value": "Electronics", "evidence_metric": "revenue_by_category"},
        {"finding": "total_revenue", "value": 8000, "evidence_metric": "total_completed_revenue"},
    ],
    "filter_applied": "status=completed",
    "excluded_statuses": ["pending", "cancelled"],
    "currency_unit": "unspecified",
    "limitations": [
        "small_synthetic_dataset",
        "no_cost_data_profit_unavailable",
        "no_date_field_trend_analysis_unavailable",
    ],
}


def valid_result():
    return {
        "total_completed_revenue": 8000,
        "completed_transaction_count": 10,
        "revenue_by_city": {
            "Pune": 2500, "Mumbai": 2200, "Delhi": 1900, "Bengaluru": 1400
        },
        "revenue_by_category": {
            "Electronics": 4700, "Grocery": 2400, "Home": 900
        },
        "highest_revenue_city": "Pune",
        "highest_revenue_category": "Electronics",
        "key_findings": [
            {"finding": "top_city", "value": "Pune", "evidence_metric": "revenue_by_city"},
            {"finding": "top_category", "value": "Electronics", "evidence_metric": "revenue_by_category"},
            {"finding": "total_revenue", "value": 8000, "evidence_metric": "total_completed_revenue"},
        ],
        "filter_applied": "status=completed",
        "excluded_statuses": ["pending", "cancelled"],
        "currency_unit": "unspecified",
        "limitations": [
            "small_synthetic_dataset",
            "no_cost_data_profit_unavailable",
            "no_date_field_trend_analysis_unavailable",
        ],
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
