def test_can_make_subsequence_examples(solution):
    assert solution.canMakeSubsequence("cat", "chat")
    assert not solution.canMakeSubsequence("plane", "apple")


def test_can_make_subsequence_trivial(solution):
    # Single character that already matches.
    assert solution.canMakeSubsequence("a", "a")
    # Single character that requires the one replacement.
    assert solution.canMakeSubsequence("a", "b")
    # Empty-like but constraints start at 1; longer impossible.
    assert not solution.canMakeSubsequence("ab", "a")
