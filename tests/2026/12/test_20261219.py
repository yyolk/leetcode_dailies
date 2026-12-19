def test_is_prefix_string_examples(solution):
    # Example 1: s formed by first 3 words
    assert (
        solution.isPrefixString(
            "iloveleetcode", ["i", "love", "leetcode", "apples"]
        )
        is True
    )

    # Example 2: cannot form s from any prefix of words
    assert (
        solution.isPrefixString(
            "iloveleetcode", ["apples", "i", "love", "leetcode"]
        )
        is False
    )


def test_is_prefix_string_single_word(solution):
    # Trivial identity: single word matches s exactly
    assert solution.isPrefixString("leetcode", ["leetcode"]) is True


def test_is_prefix_string_mismatch(solution):
    # Word longer than remaining s or characters differ
    assert solution.isPrefixString("a", ["aa"]) is False
