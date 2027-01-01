def _set_bad_version(solution, bad: int) -> None:
    """Inject a mock isBadVersion into the solution module."""

    def is_bad_version(version: int) -> bool:
        return version >= bad

    solution.firstBadVersion.__globals__["isBadVersion"] = is_bad_version


def test_first_bad_version_examples(solution):
    # Official Example 1: n = 5, bad = 4 → 4
    _set_bad_version(solution, 4)
    assert solution.firstBadVersion(5) == 4

    # Official Example 2: n = 1, bad = 1 → 1
    _set_bad_version(solution, 1)
    assert solution.firstBadVersion(1) == 1


def test_first_bad_version_trivial(solution):
    # First version is bad (identity case).
    _set_bad_version(solution, 1)
    assert solution.firstBadVersion(1) == 1

    # Last version is the first bad.
    _set_bad_version(solution, 5)
    assert solution.firstBadVersion(5) == 5
