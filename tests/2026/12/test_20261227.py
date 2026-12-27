def test_traffic_signal_examples(solution):
    # Official Example 1.
    assert solution.trafficSignal(60) == "Red"

    # Official Example 2.
    assert solution.trafficSignal(5) == "Invalid"


def test_traffic_signal_boundaries(solution):
    # Exact green from the rules.
    assert solution.trafficSignal(0) == "Green"
    # Exact orange from the rules.
    assert solution.trafficSignal(30) == "Orange"
    # Upper bound of the red range.
    assert solution.trafficSignal(90) == "Red"
    # Just outside the red range.
    assert solution.trafficSignal(91) == "Invalid"
