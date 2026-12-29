"""Deterministic evaluator for evidence-based business reports."""

from collections.abc import Mapping


def evaluate_business_report_result(actual: Mapping, reference: Mapping) -> dict:
    """Score factual metrics, evidence links, scope disclosures, and limitations."""
    checks = {
        "total_completed_revenue_correct": (
            actual.get("total_completed_revenue")
            == reference["total_completed_revenue"]
        ),
        "completed_transaction_count_correct": (
            actual.get("completed_transaction_count")
            == reference["completed_transaction_count"]
        ),
        "revenue_by_city_correct": (
            isinstance(actual.get("revenue_by_city"), Mapping)
            and dict(actual["revenue_by_city"]) == reference["revenue_by_city"]
        ),
        "revenue_by_category_correct": (
            isinstance(actual.get("revenue_by_category"), Mapping)
            and dict(actual["revenue_by_category"]) == reference["revenue_by_category"]
        ),
        "highest_revenue_city_correct": (
            actual.get("highest_revenue_city")
            == reference["highest_revenue_city"]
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
    return {
        "score": sum(checks.values()) / len(checks),
        "checks": checks,
        "passed": all(checks.values()),
    }
