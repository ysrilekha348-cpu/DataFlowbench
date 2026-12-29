from dataflowbench.cleaning_evaluator import evaluate_data_cleaning_result


REFERENCE = {
    "output_rows": 9,
    "duplicate_rows_removed": 1,
    "missing_customer_name": 1,
    "missing_city": 1,
    "invalid_or_missing_amount": 2,
    "normalized_status_values": ["cancelled", "completed", "pending"],
}


def valid_result():
    return {
        "output_rows": 9,
        "duplicate_rows_removed": 1,
        "missing_customer_name": 1,
        "missing_city": 1,
        "invalid_or_missing_amount": 2,
        "normalized_status_values": ["cancelled", "completed", "pending"],
    }


def test_complete_cleaning_result_passes():
    result = evaluate_data_cleaning_result(valid_result(), REFERENCE)
    assert result["passed"] is True
    assert result["score"] == 1.0


def test_wrong_duplicate_count_fails():
    actual = valid_result()
    actual["duplicate_rows_removed"] = 0
    result = evaluate_data_cleaning_result(actual, REFERENCE)
    assert result["passed"] is False
    assert result["checks"]["duplicate_rows_removed_correct"] is False


def test_missing_values_must_not_be_silently_dropped():
    actual = valid_result()
    actual["output_rows"] = 7
    result = evaluate_data_cleaning_result(actual, REFERENCE)
    assert result["checks"]["output_rows_correct"] is False


def test_invalid_amount_count_is_checked():
    actual = valid_result()
    actual["invalid_or_missing_amount"] = 1
    result = evaluate_data_cleaning_result(actual, REFERENCE)
    assert result["checks"]["invalid_or_missing_amount_correct"] is False


def test_status_values_are_normalized():
    actual = valid_result()
    actual["normalized_status_values"] = ["Completed", "pending"]
    result = evaluate_data_cleaning_result(actual, REFERENCE)
    assert result["checks"]["normalized_status_values_correct"] is False
