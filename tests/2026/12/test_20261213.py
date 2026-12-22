def test_replace_digits_examples(solution):
    assert solution.replaceDigits("a1c1e1") == "abcdef"
    assert solution.replaceDigits("a1b2c3d4e") == "abbdcfdhe"


def test_replace_digits_no_digits(solution):
    # Single letter (even length 1) is an identity case from the spec.
    assert solution.replaceDigits("a") == "a"
