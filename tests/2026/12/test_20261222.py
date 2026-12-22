def test_min_deletion_examples(solution):
    # Official Example 1.
    assert solution.minDeletion("abc", 2) == 1

    # Official Example 2.
    assert solution.minDeletion("aabb", 2) == 0

    # Official Example 3.
    assert solution.minDeletion("yyyzz", 1) == 2

    # Trivial single-character case (already <= k).
    assert solution.minDeletion("a", 1) == 0
