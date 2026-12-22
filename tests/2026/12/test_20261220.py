def test_sub_array_ranges_examples(solution):
    # Official Example 1 from the problem statement.
    assert solution.subArrayRanges([1, 2, 3]) == 4
    # Official Example 2.
    assert solution.subArrayRanges([1, 3, 3]) == 4
    # Official Example 3.
    assert solution.subArrayRanges([4, -2, -3, 4, 1]) == 59
    # Trivial single-element case (range is always 0).
    assert solution.subArrayRanges([1]) == 0
