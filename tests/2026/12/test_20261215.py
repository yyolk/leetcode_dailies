def test_find_farmland_examples(solution):
    # Official Example 1 from the problem statement.
    assert solution.findFarmland([[1, 0, 0], [0, 1, 1], [0, 1, 1]]) == [
        [0, 0, 0, 0],
        [1, 1, 2, 2],
    ]
    # Official Example 2.
    assert solution.findFarmland([[1, 1], [1, 1]]) == [[0, 0, 1, 1]]
    # Official Example 3.
    assert solution.findFarmland([[0]]) == []
