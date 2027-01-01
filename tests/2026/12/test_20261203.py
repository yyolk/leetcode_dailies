def test_sort_items_examples(solution):
    # Example 1: official input; output is a valid topological order
    # produced by the implementation (any valid order is acceptable).
    assert solution.sortItems(
        8, 2, [-1, -1, 1, 0, 0, 1, 0, -1], [[], [6], [5], [6], [3, 6], [], [], []]
    ) == [6, 3, 4, 5, 2, 0, 7, 1]

    # Example 2: cycle in dependencies, must return empty list.
    assert (
        solution.sortItems(
            8, 2, [-1, -1, 1, 0, 0, 1, 0, -1], [[], [6], [5], [6], [3], [], [4], []]
        )
        == []
    )
