def test_valid_arrangement_examples(solution):
    # Official Example 1.
    assert solution.validArrangement([[5, 1], [4, 5], [11, 9], [9, 4]]) == [
        [11, 9],
        [9, 4],
        [4, 5],
        [5, 1],
    ]

    # Official Example 2.
    assert solution.validArrangement([[1, 3], [3, 2], [2, 1]]) == [
        [1, 3],
        [3, 2],
        [2, 1],
    ]

    # Official Example 3.
    assert solution.validArrangement([[1, 2], [1, 3], [2, 1]]) == [
        [1, 2],
        [2, 1],
        [1, 3],
    ]
