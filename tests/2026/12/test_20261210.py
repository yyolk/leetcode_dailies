def test_array_change_examples(solution):
    # Official Example 1.
    assert solution.arrayChange([1, 2, 4, 6], [[1, 3], [4, 7], [6, 1]]) == [3, 2, 7, 1]

    # Official Example 2.
    assert solution.arrayChange([1, 2], [[1, 3], [2, 1], [3, 2]]) == [2, 1]
