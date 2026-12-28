def test_min_lights_examples(solution):
    # Official Example 1.
    assert solution.minLights([0, 0, 0, 0]) == 2

    # Official Example 2.
    assert solution.minLights([0, 0, 0, 2, 0]) == 1


def test_min_lights_trivial(solution):
    # Single unlit position needs one additional bulb.
    assert solution.minLights([0]) == 1
    # Single working bulb covers itself.
    assert solution.minLights([1]) == 0
    # Fully covered by existing bulbs.
    assert solution.minLights([1, 0, 1]) == 0
