"""Small deterministic scoring utilities for the initial scaffold.

These helpers are not a validated benchmark scoring methodology.
"""

from collections.abc import Mapping


def exact_match_score(expected: Mapping, actual: Mapping) -> float:
    """Return the fraction of expected keys with exactly matching values.

    Extra keys in actual are ignored. An empty expected mapping scores 1.0.
    """
    if not expected:
        return 1.0

    matched = sum(
        1 for key, expected_value in expected.items()
        if key in actual and actual[key] == expected_value
    )
    return matched / len(expected)