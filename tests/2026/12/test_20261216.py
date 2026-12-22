def test_longest_subarray_examples(solution):
    # Official Example 1 from the problem statement.
    assert solution.longestSubarray([1, 2, 3, 1, 2]) == 4
    # Official Example 2.
    assert solution.longestSubarray([2, 2, 2, 2, 2]) == 5
    # Trivial single-element case.
    assert solution.longestSubarray([1]) == 1
