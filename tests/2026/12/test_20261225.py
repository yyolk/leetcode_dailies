def test_flip_lights_examples(solution):
    # Official Example 1.
    assert solution.flipLights(1, 1) == 2

    # Official Example 2.
    assert solution.flipLights(2, 1) == 3

    # Official Example 3.
    assert solution.flipLights(3, 1) == 4


def test_flip_lights_zero_presses(solution):
    # Trivial identity: zero presses leaves the initial all-on state.
    assert solution.flipLights(1, 0) == 1
    assert solution.flipLights(5, 0) == 1
