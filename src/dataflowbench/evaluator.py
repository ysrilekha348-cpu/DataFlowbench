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

def evaluate_revenue_result_v2(actual: Mapping, reference: Mapping) -> dict:
    """Evaluate revenue-by-city v2 with explicit semantic alternatives for exclusions.

    Accept either the boolean true or a list that identifies exactly the excluded
    transactions by transaction_id and their pending/cancelled status.
    """
    expected_totals = reference["revenue_by_city"]
    actual_totals = actual.get("revenue_by_city", {})
    totals_correct = (
        isinstance(actual_totals, Mapping)
        and set(actual_totals) == set(expected_totals)
        and all(actual_totals.get(city) == expected for city, expected in expected_totals.items())
    )
    highest_city_correct = actual.get("highest_revenue_city") == reference["highest_revenue_city"]

    exclusion_value = actual.get("excluded_pending_and_cancelled")
    if exclusion_value is True:
        exclusions_reported = True
    elif isinstance(exclusion_value, list):
        expected_ids = set(reference["excluded_transactions"])
        observed = {}
        valid_items = True
        for item in exclusion_value:
            if not isinstance(item, Mapping):
                valid_items = False
                break
            transaction_id = item.get("transaction_id")
            status = item.get("status")
            if not isinstance(transaction_id, str) or status not in {"pending", "cancelled"}:
                valid_items = False
                break
            if transaction_id in observed:
                valid_items = False
                break
            observed[transaction_id] = status
        expected_statuses = reference.get("excluded_transaction_statuses", {})
        exclusions_reported = (
            valid_items
            and set(observed) == expected_ids
            and all(observed[key] == expected_statuses.get(key) for key in expected_ids)
        )
    else:
        exclusions_reported = False

    checks = {
        "city_totals_correct": bool(totals_correct),
        "highest_revenue_city_correct": bool(highest_city_correct),
        "exclusion_rule_reported": bool(exclusions_reported),
    }
    return {"score": sum(checks.values()) / len(checks), "checks": checks, "passed": all(checks.values())}
