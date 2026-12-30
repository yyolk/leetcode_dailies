def test_kth_distinct_examples(solution):
    # Official Example 1.
    assert solution.kthDistinct(["d", "b", "c", "b", "c", "a"], 2) == "a"

    # Official Example 2.
    assert solution.kthDistinct(["aaa", "aa", "a"], 1) == "aaa"

    # Official Example 3.
    assert solution.kthDistinct(["a", "b", "a"], 3) == ""


def test_kth_distinct_trivial(solution):
    # Single distinct string is returned when k == 1.
    assert solution.kthDistinct(["only"], 1) == "only"
