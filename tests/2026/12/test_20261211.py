def test_can_make_subsequence_examples(solution):
    assert solution.canMakeSubsequence("cat", "chat") == True
    assert solution.canMakeSubsequence("plane", "apple") == False


def test_can_make_subsequence_trivial(solution):
    # Single character that already matches.
    assert solution.canMakeSubsequence("a", "a") == True
    # Single character that requires the one replacement.
    assert solution.canMakeSubsequence("a", "b") == True
    # Empty-like but constraints start at 1; longer impossible.
    assert solution.canMakeSubsequence("ab", "a") == False
