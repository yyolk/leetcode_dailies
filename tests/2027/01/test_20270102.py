def test_second_highest_examples(solution):
    # Official Example 1: digits [1, 2, 3] → second largest is 2.
    assert solution.secondHighest("dfa12321afd") == 2

    # Official Example 2: only digit 1 → no second largest.
    assert solution.secondHighest("abc1111") == -1
