def test_longest_arithmetic_examples(solution):
    # Official Example 1 from the problem statement.
    assert solution.longestArithmetic([9, 7, 5, 10, 1]) == 5
    # Official Example 2.
    assert solution.longestArithmetic([1, 2, 6, 7]) == 3
    # Fully arithmetic array needs no change.
    assert solution.longestArithmetic([1, 2, 3, 4]) == 4
