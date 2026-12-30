"""Artifact-level evaluator for the descriptive exploratory-analysis task."""

from collections.abc import Mapping


def _numeric_equal(actual, expected):
    return (
        isinstance(actual, (int, float))
        and not isinstance(actual, bool)
        and actual == expected
    )


def evaluate_exploratory_analysis_result(actual: Mapping, reference: Mapping) -> dict:
    """Check summary statistics and the row-level evidence used to derive them."""
    scalar_keys = (
        "completed_transaction_count",
        "total_completed_revenue",
        "mean_transaction_amount",
        "median_transaction_amount",
        "minimum_transaction_amount",
        "maximum_transaction_amount",
    )
    checks = {
        f"{key}_correct": _numeric_equal(actual.get(key), reference[key])
        for key in scalar_keys
    }

    for key in ("completed_category_counts", "all_row_status_counts"):
        observed = actual.get(key)
        expected = reference[key]
        checks[f"{key}_correct"] = (
            isinstance(observed, Mapping)
            and dict(observed) == expected
            and all(
                isinstance(value, int) and not isinstance(value, bool)
                for value in observed.values()
            )
        )

    checks["analysis_filter_correct"] = (
        actual.get("analysis_filter") == reference["analysis_filter"]
    )
    checks["included_transaction_ids_correct"] = (
        actual.get("included_transaction_ids")
        == reference["included_transaction_ids"]
    )
    amounts = actual.get("completed_amount_values")
    checks["completed_amount_values_correct"] = (
        isinstance(amounts, list)
        and len(amounts) == len(reference["completed_amount_values"])
        and all(
            _numeric_equal(got, expected)
            for got, expected in zip(amounts, reference["completed_amount_values"])
        )
    )

    return {
        "score": sum(checks.values()) / len(checks),
        "checks": checks,
        "passed": all(checks.values()),
    }
