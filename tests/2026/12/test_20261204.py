def test_first_matching_character_from_both_ends_examples(solution):
    # Official Example 1
    assert solution.firstMatchingIndex("abcacbd") == 1

    # Official Example 2
    assert solution.firstMatchingIndex("abc") == 1

    # Official Example 3
    assert solution.firstMatchingIndex("abcdab") == -1


def test_first_matching_character_from_both_ends_single(solution):
    # Trivial single-character case: positions coincide, return 0.
    assert solution.firstMatchingIndex("a") == 0
