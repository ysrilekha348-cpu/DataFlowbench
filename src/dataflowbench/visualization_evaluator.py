"""Artifact-level evaluator for chart specifications and source-row evidence."""

from collections import defaultdict
from collections.abc import Mapping


def _strict_scalar_equal(actual, expected):
    if isinstance(expected, bool):
        return isinstance(actual, bool) and actual is expected
    if isinstance(expected, (int, float)):
        return (
            isinstance(actual, (int, float))
            and not isinstance(actual, bool)
            and actual == expected
        )
    return type(actual) is type(expected) and actual == expected


def _records_match(actual, expected):
    if not isinstance(actual, list) or len(actual) != len(expected):
        return False
    for observed_row, expected_row in zip(actual, expected):
        if not isinstance(observed_row, Mapping) or set(observed_row) != set(expected_row):
            return False
        if not all(
            _strict_scalar_equal(observed_row[key], expected_row[key])
            for key in expected_row
        ):
            return False
    return True


def evaluate_visualization_result(actual: Mapping, reference: Mapping) -> dict:
    """Check chart semantics, plotted values, and the source rows behind them."""
    scalar_keys = (
        "chart_type",
        "x_field",
        "y_field",
        "aggregation",
        "sort_by",
        "sort_direction",
    )
    checks = {
        f"{key}_correct": actual.get(key) == reference[key]
        for key in scalar_keys
    }

    observed_filters = actual.get("filters")
    checks["filters_correct"] = (
        isinstance(observed_filters, Mapping)
        and dict(observed_filters) == reference["filters"]
    )

    observed_data = actual.get("data")
    expected_data = reference["data"]
    checks["data_values_correct"] = _records_match(observed_data, expected_data)

    observed_categories = (
        [row.get("category") for row in observed_data]
        if isinstance(observed_data, list)
        and all(isinstance(row, Mapping) for row in observed_data)
        else []
    )
    expected_categories = [row["category"] for row in expected_data]
    checks["category_coverage_and_order_correct"] = (
        observed_categories == expected_categories
    )

    source_rows = actual.get("included_transactions")
    expected_source_rows = reference["included_transactions"]
    checks["included_transactions_correct"] = _records_match(
        source_rows, expected_source_rows
    )

    computed = defaultdict(int)
    source_rows_valid = (
        isinstance(source_rows, list)
        and all(
            isinstance(row, Mapping)
            and isinstance(row.get("category"), str)
            and isinstance(row.get("amount"), (int, float))
            and not isinstance(row.get("amount"), bool)
            for row in source_rows
        )
    )
    if source_rows_valid:
        for row in source_rows:
            computed[row["category"]] += row["amount"]
    computed_data = [
        {"category": category, "amount": amount}
        for category, amount in sorted(
            computed.items(), key=lambda item: (-item[1], item[0])
        )
    ]
    checks["chart_values_match_source_rows"] = (
        source_rows_valid and _records_match(computed_data, observed_data)
    )

    return {
        "score": sum(checks.values()) / len(checks),
        "checks": checks,
        "passed": all(checks.values()),
    }
