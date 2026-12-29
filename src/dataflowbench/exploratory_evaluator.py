"""Deterministic evaluator for the descriptive exploratory-analysis task."""

from collections.abc import Mapping


def evaluate_exploratory_analysis_result(actual: Mapping, reference: Mapping) -> dict:
    """Check descriptive statistics, category counts, and original status counts."""
    scalar_keys = (
        "completed_transaction_count",
        "total_completed_revenue",
        "mean_transaction_amount",
        "median_transaction_amount",
        "minimum_transaction_amount",
        "maximum_transaction_amount",
    )
    checks = {
        f"{key}_correct": actual.get(key) == reference[key]
        for key in scalar_keys
    }
    for key in ("completed_category_counts", "all_row_status_counts"):
        observed = actual.get(key)
        expected = reference[key]
        checks[f"{key}_correct"] = (
            isinstance(observed, Mapping)
            and dict(observed) == expected
        )
    return {
        "score": sum(checks.values()) / len(checks),
        "checks": checks,
        "passed": all(checks.values()),
    }
