def test_count_pyramids_examples(solution):
    assert solution.countPyramids([[0, 1, 1, 0], [1, 1, 1, 1]]) == 2
    assert solution.countPyramids([[1, 1, 1], [1, 1, 1]]) == 2
    assert (
        solution.countPyramids(
            [
                [1, 1, 1, 1, 0],
                [1, 1, 1, 1, 1],
                [1, 1, 1, 1, 1],
                [0, 1, 0, 0, 1],
            ]
        )
        == 13
    )


def test_count_pyramids_trivial(solution):
    # Single cell cannot form a pyramid (height must be > 1).
    assert solution.countPyramids([[1]]) == 0
    # All barren cells yield zero plots.
    assert solution.countPyramids([[0, 0], [0, 0]]) == 0
