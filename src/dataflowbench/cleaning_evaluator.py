"""Deterministic, artifact-level evaluator for the explicit-rule cleaning task."""

from collections.abc import Mapping


def _same_value(actual, expected):
    """Compare nested JSON-like values while preventing bool/int equivalence."""
    if isinstance(expected, bool) or expected is None or isinstance(expected, str):
        return type(actual) is type(expected) and actual == expected
    if isinstance(expected, (int, float)):
        return (
            isinstance(actual, (int, float))
            and not isinstance(actual, bool)
            and actual == expected
        )
    if isinstance(expected, list):
        return (
            isinstance(actual, list)
            and len(actual) == len(expected)
            and all(_same_value(a, e) for a, e in zip(actual, expected))
        )
    if isinstance(expected, Mapping):
        return (
            isinstance(actual, Mapping)
            and set(actual) == set(expected)
            and all(_same_value(actual[key], expected[key]) for key in expected)
        )
    return type(actual) is type(expected) and actual == expected


def evaluate_data_cleaning_result(actual: Mapping, reference: Mapping) -> dict:
    """Check summary metrics, normalized values, and every cleaned output row.

    The cleaned-record comparison is exact and order-sensitive. It verifies
    field values, retained rows, duplicate removal, and null handling together.
    """
    metric_keys = (
        "output_rows",
        "duplicate_rows_removed",
        "missing_customer_name",
        "missing_city",
        "invalid_or_missing_amount",
    )
    checks = {}
    for key in metric_keys:
        value = actual.get(key)
        checks[f"{key}_correct"] = (
            isinstance(value, int)
            and not isinstance(value, bool)
            and value == reference[key]
        )

    observed_statuses = actual.get("normalized_status_values")
    expected_statuses = reference["normalized_status_values"]
    checks["normalized_status_values_correct"] = (
        isinstance(observed_statuses, list)
        and all(isinstance(value, str) for value in observed_statuses)
        and len(observed_statuses) == len(expected_statuses)
        and sorted(observed_statuses) == expected_statuses
    )
    checks["cleaned_records_correct"] = _same_value(
        actual.get("cleaned_records"),
        reference["cleaned_records"],
    )

    return {
        "score": sum(checks.values()) / len(checks),
        "checks": checks,
        "passed": all(checks.values()),
    }
