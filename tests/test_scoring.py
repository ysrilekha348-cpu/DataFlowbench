from dataflowbench.scoring import exact_match_score


def test_all_expected_values_match():
    assert exact_match_score({"Pune": 120, "Delhi": 80}, {"Pune": 120, "Delhi": 80}) == 1.0


def test_partial_match():
    assert exact_match_score({"Pune": 120, "Delhi": 80}, {"Pune": 120, "Delhi": 70}) == 0.5


def test_extra_actual_keys_are_ignored():
    assert exact_match_score({"Pune": 120}, {"Pune": 120, "Mumbai": 40}) == 1.0


def test_empty_expected_mapping():
    assert exact_match_score({}, {}) == 1.0