"""Deterministic checks for the illustrative revenue-by-city task."""

from collections.abc import Mapping


def evaluate_revenue_result(actual: Mapping, reference: Mapping) -> dict:
    """Evaluate a structured agent answer against a reference answer.

    Expected actual format:
      {
        "revenue_by_city": {"Pune": 2500, ...},
        "highest_revenue_city": "Pune",
        "excluded_pending_and_cancelled": true
      }

    Returns transparent component checks and an unweighted score.
    This is a starter evaluator for one illustrative task, not a
    validated general-purpose benchmark metric.
    """
    expected_totals = reference["revenue_by_city"]
    actual_totals = actual.get("revenue_by_city", {})

    totals_correct = (
        isinstance(actual_totals, Mapping)
        and set(actual_totals) == set(expected_totals)
        and all(
            actual_totals.get(city) == expected
            for city, expected in expected_totals.items()
        )
    )
    highest_city_correct = (
        actual.get("highest_revenue_city")
        == reference["highest_revenue_city"]
    )
    exclusions_reported = actual.get("excluded_pending_and_cancelled") is True

    checks = {
        "city_totals_correct": bool(totals_correct),
        "highest_revenue_city_correct": bool(highest_city_correct),
        "exclusion_rule_reported": bool(exclusions_reported),
    }
    score = sum(checks.values()) / len(checks)
    return {"score": score, "checks": checks, "passed": all(checks.values())}