from dataflowbench.cleaning_evaluator import evaluate_data_cleaning_result


REFERENCE = {
    "output_rows": 9,
    "duplicate_rows_removed": 1,
    "missing_customer_name": 1,
    "missing_city": 1,
    "invalid_or_missing_amount": 2,
    "normalized_status_values": ["cancelled", "completed", "pending"],
    "cleaned_records": [
        {"order_id":"O001","customer_name":"Asha","city":"Pune","amount":1200,"status":"completed"},
        {"order_id":"O002","customer_name":"Ravi","city":"Mumbai","amount":850,"status":"completed"},
        {"order_id":"O003","customer_name":"","city":"Delhi","amount":600,"status":"pending"},
        {"order_id":"O004","customer_name":"Neha","city":"Pune","amount":None,"status":"completed"},
        {"order_id":"O005","customer_name":"Imran","city":"","amount":450,"status":"cancelled"},
        {"order_id":"O006","customer_name":"Meera","city":"Chennai","amount":700,"status":"completed"},
        {"order_id":"O007","customer_name":"Kiran","city":"Delhi","amount":900,"status":"completed"},
        {"order_id":"O008","customer_name":"Dev","city":"Mumbai","amount":None,"status":"pending"},
        {"order_id":"O009","customer_name":"Sara","city":"Jaipur","amount":500,"status":"completed"},
    ],
}


def valid_result():
    return {
        "output_rows": 9,
        "duplicate_rows_removed": 1,
        "missing_customer_name": 1,
        "missing_city": 1,
        "invalid_or_missing_amount": 2,
        "normalized_status_values": ["cancelled", "completed", "pending"],
        "cleaned_records": [dict(row) for row in REFERENCE["cleaned_records"]],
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


def test_wrong_cleaned_cell_fails_even_when_summary_is_correct():
    actual = valid_result()
    actual["cleaned_records"][0]["city"] = "Mumbai"
    result = evaluate_data_cleaning_result(actual, REFERENCE)
    assert result["checks"]["cleaned_records_correct"] is False
    assert result["passed"] is False


def test_dropped_row_fails_record_level_check():
    actual = valid_result()
    actual["cleaned_records"].pop(2)
    result = evaluate_data_cleaning_result(actual, REFERENCE)
    assert result["checks"]["cleaned_records_correct"] is False


def test_invalid_amount_must_be_null_not_a_string():
    actual = valid_result()
    actual["cleaned_records"][3]["amount"] = "null"
    result = evaluate_data_cleaning_result(actual, REFERENCE)
    assert result["checks"]["cleaned_records_correct"] is False


def test_boolean_cannot_pass_as_integer_metric():
    actual = valid_result()
    actual["output_rows"] = True
    result = evaluate_data_cleaning_result(actual, REFERENCE)
    assert result["checks"]["output_rows_correct"] is False


def test_reordered_records_fail_order_preservation_check():
    actual = valid_result()
    actual["cleaned_records"].reverse()
    result = evaluate_data_cleaning_result(actual, REFERENCE)
    assert result["checks"]["cleaned_records_correct"] is False
