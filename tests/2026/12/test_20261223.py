def test_appeal_sum_examples(solution):
    # Official Example 1.
    assert solution.appealSum("abbca") == 28

    # Official Example 2.
    assert solution.appealSum("code") == 20

    # Single-element identity case.
    assert solution.appealSum("a") == 1
