def test_minimum_cost_examples(solution):
    # Example 1
    assert solution.minimumCost([3, 1, 4], [4, 6, 6], 1) == 110

    # Example 2
    assert (
        solution.minimumCost(
            [4, 8, 5, 1, 14, 2, 2, 12, 1],
            [7, 2, 8, 4, 2, 2, 1, 1, 2],
            7,
        )
        == 985
    )


def test_minimum_cost_single_element(solution):
    # Trivial: one element, one subarray (i = 1).
    assert solution.minimumCost([5], [3], 2) == (5 + 2 * 1) * 3
