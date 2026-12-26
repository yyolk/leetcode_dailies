def test_toggle_light_bulbs_examples(solution):
    # Official Example 1.
    assert solution.toggleLightBulbs([10, 30, 20, 10]) == [20, 30]

    # Official Example 2.
    assert solution.toggleLightBulbs([100, 100]) == []


def test_toggle_light_bulbs_single(solution):
    # Trivial single-element case: one toggle turns it on.
    assert solution.toggleLightBulbs([1]) == [1]
