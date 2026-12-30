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
    "analysis_filter": "status == completed",
    "included_transaction_ids": ["TX001","TX002","TX003","TX004","TX005","TX007","TX008","TX009","TX010","TX011"],
    "completed_amount_values": [1200,800,500,1500,700,900,600,400,1100,300],
}


def valid_result():
    return dict(REFERENCE)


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
    actual["completed_category_counts"] = dict(actual["completed_category_counts"])
    actual["completed_category_counts"]["Home"] = 3
    result = evaluate_exploratory_analysis_result(actual, REFERENCE)
    assert result["checks"]["completed_category_counts_correct"] is False


def test_status_counts_include_all_original_rows():
    actual = valid_result()
    actual["all_row_status_counts"] = {"completed": 10}
    result = evaluate_exploratory_analysis_result(actual, REFERENCE)
    assert result["checks"]["all_row_status_counts_correct"] is False


def test_wrong_filter_fails():
    actual = valid_result()
    actual["analysis_filter"] = "all rows"
    result = evaluate_exploratory_analysis_result(actual, REFERENCE)
    assert result["checks"]["analysis_filter_correct"] is False


def test_pending_and_cancelled_rows_cannot_be_included():
    actual = valid_result()
    actual["included_transaction_ids"] = REFERENCE["included_transaction_ids"] + ["TX006", "TX012"]
    result = evaluate_exploratory_analysis_result(actual, REFERENCE)
    assert result["checks"]["included_transaction_ids_correct"] is False


def test_wrong_source_amount_fails_even_if_summary_is_unchanged():
    actual = valid_result()
    actual["completed_amount_values"] = list(REFERENCE["completed_amount_values"])
    actual["completed_amount_values"][0] = 999
    result = evaluate_exploratory_analysis_result(actual, REFERENCE)
    assert result["checks"]["completed_amount_values_correct"] is False


def test_boolean_does_not_pass_as_numeric_statistic():
    actual = valid_result()
    actual["total_completed_revenue"] = True
    result = evaluate_exploratory_analysis_result(actual, REFERENCE)
    assert result["checks"]["total_completed_revenue_correct"] is False


def test_missing_evidence_fails():
    actual = valid_result()
    actual.pop("included_transaction_ids")
    result = evaluate_exploratory_analysis_result(actual, REFERENCE)
    assert result["checks"]["included_transaction_ids_correct"] is False
