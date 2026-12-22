def test_possibly_equals_examples(solution):
    # Official Example 1.
    assert solution.possiblyEquals("internationalization", "i18n") is True

    # Official Example 2.
    assert solution.possiblyEquals("l123e", "44") is True

    # Official Example 3.
    assert solution.possiblyEquals("a5b", "c5b") is False
