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


def _normalize_missing_text_fields(records):
    """Treat JSON null and blank source fields as equivalent for name/city only."""
    if not isinstance(records, list):
        return records
    normalized = []
    for record in records:
        if not isinstance(record, Mapping):
            normalized.append(record)
            continue
        item = dict(record)
        for field in ("customer_name", "city"):
            if item.get(field) is None:
                item[field] = ""
        normalized.append(item)
    return normalized


def evaluate_data_cleaning_result(actual: Mapping, reference: Mapping) -> dict:
    """Evaluate the documented nested response and legacy flat response formats.

    Accepts cleaned_data or cleaned_records; metrics may be nested under
    summary_metrics/summary or supplied at the top level. Missing text fields
    may be represented as null or empty strings, consistent with the task's
    instruction not to impute missing values.
    """
    summary = actual.get("summary_metrics", actual.get("summary", actual))
    if not isinstance(summary, Mapping):
        summary = {}

    metric_keys = (
        "output_rows",
        "duplicate_rows_removed",
        "missing_customer_name",
        "missing_city",
        "invalid_or_missing_amount",
    )
    checks = {}
    for key in metric_keys:
        value = summary.get(key)
        checks[f"{key}_correct"] = (
            isinstance(value, int)
            and not isinstance(value, bool)
            and value == reference[key]
        )

    observed_statuses = summary.get("normalized_status_values")
    expected_statuses = reference["normalized_status_values"]
    checks["normalized_status_values_correct"] = (
        isinstance(observed_statuses, list)
        and all(isinstance(value, str) for value in observed_statuses)
        and len(observed_statuses) == len(expected_statuses)
        and sorted(observed_statuses) == expected_statuses
    )

    observed_records = actual.get("cleaned_data", actual.get("cleaned_records"))
    observed_records = _normalize_missing_text_fields(observed_records)
    checks["cleaned_records_correct"] = _same_value(
        observed_records,
        reference["cleaned_records"],
    )

    return {
        "score": sum(checks.values()) / len(checks),
        "checks": checks,
        "passed": all(checks.values()),
    }
