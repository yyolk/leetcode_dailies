def test_match_replacement_examples(solution):
    # Official Example 1.
    assert (
        solution.matchReplacement(
            "fool3e7bar", "leet", [["e", "3"], ["t", "7"], ["t", "8"]]
        )
        is True
    )

    # Official Example 2.
    assert (
        solution.matchReplacement("fooleetbar", "f00l", [["o", "0"]])
        is False
    )

    # Official Example 3.
    assert (
        solution.matchReplacement(
            "Fool33tbaR",
            "leetd",
            [["e", "3"], ["t", "7"], ["t", "8"], ["d", "b"], ["p", "b"]],
        )
        is True
    )
