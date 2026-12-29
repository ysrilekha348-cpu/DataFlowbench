"""Deterministic checks for illustrative DataFlowBench tasks."""

from collections.abc import Mapping


def evaluate_revenue_result(actual: Mapping, reference: Mapping) -> dict:
    """Evaluate a structured answer for the revenue-by-city task."""
    expected_totals = reference["revenue_by_city"]
    actual_totals = actual.get("revenue_by_city", {})
    totals_correct = (
        isinstance(actual_totals, Mapping)
        and set(actual_totals) == set(expected_totals)
        and all(actual_totals.get(city) == expected for city, expected in expected_totals.items())
    )
    highest_city_correct = actual.get("highest_revenue_city") == reference["highest_revenue_city"]
    exclusions_reported = actual.get("excluded_pending_and_cancelled") is True
    checks = {
        "city_totals_correct": bool(totals_correct),
        "highest_revenue_city_correct": bool(highest_city_correct),
        "exclusion_rule_reported": bool(exclusions_reported),
    }
    return {"score": sum(checks.values()) / len(checks), "checks": checks, "passed": all(checks.values())}


def evaluate_ticket_quality_result(actual: Mapping, reference: Mapping) -> dict:
    """Evaluate counts reported for the support-ticket data quality task."""
    keys = (
        "total_rows",
        "distinct_ticket_ids",
        "duplicate_rows_beyond_first",
        "missing_priority_values",
    )
    checks = {
        key: isinstance(actual.get(key), int)
        and not isinstance(actual.get(key), bool)
        and actual.get(key) == reference[key]
        for key in keys
    }
    return {"score": sum(checks.values()) / len(checks), "checks": checks, "passed": all(checks.values())}