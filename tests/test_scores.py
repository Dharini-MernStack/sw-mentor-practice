from quizscore.scores import calculate_average, pass_rate, top_n


def test_average_of_three_scores():
    assert calculate_average([60, 70, 80]) == 70


def test_pass_rate_half_pass():
    assert pass_rate([40, 60]) == 50


def test_top_two_scores():
    # Known failing test (Issue 5): top_n returns one score too few.
    assert top_n([10, 90, 70, 50], 2) == [90, 70]
