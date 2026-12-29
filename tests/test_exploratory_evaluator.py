from dataflowbench.exploratory_evaluator import evaluate_exploratory_analysis_result


REFERENCE = {
    "completed_transaction_count": 10,
    "total_completed_revenue": 8000,
    "mean_transaction_amount": 800,
    "median_transaction_amount": 750,
    "minimum_transaction_amount": 300,
    "maximum_transaction_amount": 1500,
    "completed_category_counts": {"Electronics": 4, "Grocery": 4, "Home": 2},
    "all_row_status_counts": {"completed": 10, "pending": 1, "cancelled": 1},
}


def valid_result():
    return {
        "completed_transaction_count": 10,
        "total_completed_revenue": 8000,
        "mean_transaction_amount": 800,
        "median_transaction_amount": 750,
        "minimum_transaction_amount": 300,
        "maximum_transaction_amount": 1500,
        "completed_category_counts": {"Electronics": 4, "Grocery": 4, "Home": 2},
        "all_row_status_counts": {"completed": 10, "pending": 1, "cancelled": 1},
    }


def test_correct_exploratory_result_passes():
    result = evaluate_exploratory_analysis_result(valid_result(), REFERENCE)
    assert result["passed"] is True
    assert result["score"] == 1.0


def test_wrong_median_fails():
    actual = valid_result()
    actual["median_transaction_amount"] = 800
    result = evaluate_exploratory_analysis_result(actual, REFERENCE)
    assert result["checks"]["median_transaction_amount_correct"] is False


def test_wrong_category_counts_fail():
    actual = valid_result()
    actual["completed_category_counts"]["Home"] = 3
    result = evaluate_exploratory_analysis_result(actual, REFERENCE)
    assert result["checks"]["completed_category_counts_correct"] is False


def test_status_counts_include_all_original_rows():
    actual = valid_result()
    actual["all_row_status_counts"] = {"completed": 10}
    result = evaluate_exploratory_analysis_result(actual, REFERENCE)
    assert result["checks"]["all_row_status_counts_correct"] is False


def test_wrong_filter_count_fails():
    actual = valid_result()
    actual["completed_transaction_count"] = 12
    result = evaluate_exploratory_analysis_result(actual, REFERENCE)
    assert result["checks"]["completed_transaction_count_correct"] is False
