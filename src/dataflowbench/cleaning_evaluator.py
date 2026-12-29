"""Deterministic evaluator for the explicit-rule data cleaning task."""

from collections.abc import Mapping


def evaluate_data_cleaning_result(actual: Mapping, reference: Mapping) -> dict:
    """Check required cleaning summary metrics and normalized status values."""
    metric_keys = (
        "output_rows",
        "duplicate_rows_removed",
        "missing_customer_name",
        "missing_city",
        "invalid_or_missing_amount",
    )
    checks = {
        f"{key}_correct": actual.get(key) == reference[key]
        for key in metric_keys
    }
    observed_statuses = actual.get("normalized_status_values")
    checks["normalized_status_values_correct"] = (
        isinstance(observed_statuses, list)
        and sorted(set(observed_statuses)) == reference["normalized_status_values"]
    )
    return {
        "score": sum(checks.values()) / len(checks),
        "checks": checks,
        "passed": all(checks.values()),
    }
