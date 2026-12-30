from dataflowbench.visualization_evaluator import evaluate_visualization_result


REFERENCE = {
    "chart_type": "bar",
    "x_field": "category",
    "y_field": "amount",
    "aggregation": "sum",
    "filters": {"status": "completed"},
    "sort_by": "amount",
    "sort_direction": "descending",
    "data": [
        {"category": "Electronics", "amount": 4700},
        {"category": "Grocery", "amount": 2400},
        {"category": "Home", "amount": 900},
    ],
    "included_transactions": [
        {"transaction_id":"TX001","category":"Electronics","amount":1200},
        {"transaction_id":"TX002","category":"Grocery","amount":800},
        {"transaction_id":"TX003","category":"Home","amount":500},
        {"transaction_id":"TX004","category":"Electronics","amount":1500},
        {"transaction_id":"TX005","category":"Grocery","amount":700},
        {"transaction_id":"TX007","category":"Electronics","amount":900},
        {"transaction_id":"TX008","category":"Grocery","amount":600},
        {"transaction_id":"TX009","category":"Home","amount":400},
        {"transaction_id":"TX010","category":"Electronics","amount":1100},
        {"transaction_id":"TX011","category":"Grocery","amount":300},
    ],
}


def valid_result():
    return {
        **REFERENCE,
        "filters": dict(REFERENCE["filters"]),
        "data": [dict(row) for row in REFERENCE["data"]],
        "included_transactions": [
            dict(row) for row in REFERENCE["included_transactions"]
        ],
    }


def test_correct_visualization_specification_passes():
    result = evaluate_visualization_result(valid_result(), REFERENCE)
    assert result["passed"] is True
    assert result["score"] == 1.0


def test_wrong_chart_type_fails():
    actual = valid_result()
    actual["chart_type"] = "pie"
    result = evaluate_visualization_result(actual, REFERENCE)
    assert result["checks"]["chart_type_correct"] is False


def test_missing_completed_filter_fails():
    actual = valid_result()
    actual["filters"] = {}
    result = evaluate_visualization_result(actual, REFERENCE)
    assert result["checks"]["filters_correct"] is False


def test_incorrect_category_revenue_fails():
    actual = valid_result()
    actual["data"][0]["amount"] = 4500
    result = evaluate_visualization_result(actual, REFERENCE)
    assert result["checks"]["data_values_correct"] is False


def test_wrong_sort_order_fails():
    actual = valid_result()
    actual["data"].reverse()
    result = evaluate_visualization_result(actual, REFERENCE)
    assert result["checks"]["category_coverage_and_order_correct"] is False


def test_pending_or_cancelled_transactions_cannot_be_included():
    actual = valid_result()
    actual["included_transactions"].append(
        {"transaction_id":"TX006","category":"Home","amount":250}
    )
    result = evaluate_visualization_result(actual, REFERENCE)
    assert result["checks"]["included_transactions_correct"] is False
    assert result["checks"]["chart_values_match_source_rows"] is False


def test_chart_totals_must_be_supported_by_source_rows():
    actual = valid_result()
    actual["data"][0]["amount"] = 4800
    result = evaluate_visualization_result(actual, REFERENCE)
    assert result["checks"]["data_values_correct"] is False
    assert result["checks"]["chart_values_match_source_rows"] is False


def test_missing_category_fails():
    actual = valid_result()
    actual["data"].pop()
    result = evaluate_visualization_result(actual, REFERENCE)
    assert result["checks"]["category_coverage_and_order_correct"] is False


def test_duplicate_source_transaction_fails():
    actual = valid_result()
    actual["included_transactions"].append(
        dict(actual["included_transactions"][0])
    )
    result = evaluate_visualization_result(actual, REFERENCE)
    assert result["checks"]["included_transactions_correct"] is False
    assert result["checks"]["chart_values_match_source_rows"] is False


def test_boolean_amount_does_not_pass_as_number():
    actual = valid_result()
    actual["included_transactions"][0]["amount"] = True
    result = evaluate_visualization_result(actual, REFERENCE)
    assert result["checks"]["chart_values_match_source_rows"] is False
