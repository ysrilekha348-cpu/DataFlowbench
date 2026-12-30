"""Deterministic evaluator for evidence-based business reports."""

from collections import defaultdict
from collections.abc import Mapping


def _numeric_equal(actual, expected):
    return (
        isinstance(actual, (int, float))
        and not isinstance(actual, bool)
        and actual == expected
    )


def _rows_match(actual, expected):
    if not isinstance(actual, list) or len(actual) != len(expected):
        return False
    keys = ("transaction_id", "city", "category", "amount")
    for observed, wanted in zip(actual, expected):
        if not isinstance(observed, Mapping) or set(observed) != set(keys):
            return False
        if any(
            type(observed[key]) is not type(wanted[key])
            or observed[key] != wanted[key]
            for key in keys
        ):
            return False
    return True


def evaluate_business_report_result(actual: Mapping, reference: Mapping) -> dict:
    """Check report metrics, claim-to-metric links, caveats, and row evidence."""
    checks = {
        "total_completed_revenue_correct": _numeric_equal(
            actual.get("total_completed_revenue"), reference["total_completed_revenue"]
        ),
        "completed_transaction_count_correct": (
            type(actual.get("completed_transaction_count")) is int
            and actual.get("completed_transaction_count")
            == reference["completed_transaction_count"]
        ),
        "revenue_by_city_correct": (
            isinstance(actual.get("revenue_by_city"), Mapping)
            and dict(actual["revenue_by_city"]) == reference["revenue_by_city"]
            and all(
                _numeric_equal(actual["revenue_by_city"].get(k), v)
                for k, v in reference["revenue_by_city"].items()
            )
        ),
        "revenue_by_category_correct": (
            isinstance(actual.get("revenue_by_category"), Mapping)
            and dict(actual["revenue_by_category"]) == reference["revenue_by_category"]
            and all(
                _numeric_equal(actual["revenue_by_category"].get(k), v)
                for k, v in reference["revenue_by_category"].items()
            )
        ),
        "highest_revenue_city_correct": (
            actual.get("highest_revenue_city") == reference["highest_revenue_city"]
        ),
        "highest_revenue_category_correct": (
            actual.get("highest_revenue_category")
            == reference["highest_revenue_category"]
        ),
        "key_findings_evidence_correct": (
            isinstance(actual.get("key_findings"), list)
            and actual["key_findings"] == reference["key_findings"]
        ),
        "completed_only_filter_disclosed": (
            actual.get("filter_applied") == reference["filter_applied"]
            and actual.get("excluded_statuses") == reference["excluded_statuses"]
        ),
        "currency_scope_disclosed": (
            actual.get("currency_unit") == reference["currency_unit"]
        ),
        "limitations_disclosed": (
            isinstance(actual.get("limitations"), list)
            and set(actual["limitations"]) == set(reference["limitations"])
        ),
    }

    evidence = actual.get("included_transactions")
    expected_evidence = reference["included_transactions"]
    checks["included_transaction_evidence_correct"] = _rows_match(
        evidence, expected_evidence
    )

    rows_valid = (
        isinstance(evidence, list)
        and all(
            isinstance(row, Mapping)
            and isinstance(row.get("transaction_id"), str)
            and isinstance(row.get("city"), str)
            and isinstance(row.get("category"), str)
            and isinstance(row.get("amount"), (int, float))
            and not isinstance(row.get("amount"), bool)
            for row in evidence
        )
    )
    city_totals = defaultdict(int)
    category_totals = defaultdict(int)
    total = 0
    if rows_valid:
        for row in evidence:
            total += row["amount"]
            city_totals[row["city"]] += row["amount"]
            category_totals[row["category"]] += row["amount"]

    checks["report_totals_reconcile_to_evidence"] = (
        rows_valid
        and _numeric_equal(total, actual.get("total_completed_revenue"))
        and dict(city_totals) == actual.get("revenue_by_city")
        and dict(category_totals) == actual.get("revenue_by_category")
        and len(evidence) == actual.get("completed_transaction_count")
    )

    return {
        "score": sum(checks.values()) / len(checks),
        "checks": checks,
        "passed": all(checks.values()),
    }
