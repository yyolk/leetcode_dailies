def test_resulting_string_examples(solution):
    # Official Example 1.
    assert solution.resultingString("abc") == "c"

    # Official Example 2.
    assert solution.resultingString("adcb") == ""

    # Official Example 3.
    assert solution.resultingString("zadb") == "db"


def test_resulting_string_single_character(solution):
    # Trivial identity: a single letter cannot be removed.
    assert solution.resultingString("a") == "a"
