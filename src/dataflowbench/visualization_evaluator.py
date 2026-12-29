"""Deterministic evaluator for chart specifications and chart data."""

from collections.abc import Mapping


def evaluate_visualization_result(actual: Mapping, reference: Mapping) -> dict:
    """Check chart semantics, filters, sort order, and exact plotted values."""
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
    checks["data_values_correct"] = (
        isinstance(observed_data, list)
        and observed_data == expected_data
    )

    observed_categories = (
        [row.get("category") for row in observed_data]
        if isinstance(observed_data, list)
        and all(isinstance(row, Mapping) for row in observed_data)
        else []
    )
    expected_categories = [row["category"] for row in expected_data]
    checks["descending_revenue_order_correct"] = (
        observed_categories == expected_categories
    )

    return {
        "score": sum(checks.values()) / len(checks),
        "checks": checks,
        "passed": all(checks.values()),
    }
