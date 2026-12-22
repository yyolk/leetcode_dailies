def test_nth_ugly_number_examples(solution):
    # Example 1
    assert solution.nthUglyNumber(3, 2, 3, 5) == 4

    # Example 2
    assert solution.nthUglyNumber(4, 2, 3, 4) == 6

    # Example 3
    assert solution.nthUglyNumber(5, 2, 11, 13) == 10
