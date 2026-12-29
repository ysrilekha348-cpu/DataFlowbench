"""Deterministic evaluator for the category revenue task."""

from collections.abc import Mapping


def evaluate_category_revenue_result(actual: Mapping, reference: Mapping) -> dict:
    """Score category totals, highest category, grand total, and filter disclosure."""
    expected = reference["revenue_by_category"]
    observed = actual.get("revenue_by_category", {})
    totals_correct = (
        isinstance(observed, Mapping)
        and set(observed) == set(expected)
        and all(observed.get(category) == value for category, value in expected.items())
    )
    checks = {
        "category_totals_correct": bool(totals_correct),
        "highest_category_correct": actual.get("highest_revenue_category") == reference["highest_revenue_category"],
        "grand_total_correct": actual.get("total_completed_revenue") == reference["total_completed_revenue"],
        "exclusion_rule_reported": actual.get("excluded_pending_and_cancelled") is True,
    }
    return {"score": sum(checks.values()) / len(checks), "checks": checks, "passed": all(checks.values())}
