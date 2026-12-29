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
}


def valid_result():
    return {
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
    assert result["checks"]["descending_revenue_order_correct"] is False


def test_pending_and_cancelled_rows_must_not_be_included():
    actual = valid_result()
    actual["data"][2]["amount"] = 1150
    result = evaluate_visualization_result(actual, REFERENCE)
    assert result["checks"]["data_values_correct"] is False
