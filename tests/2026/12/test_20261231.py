def test_find_center_examples(solution):
    # Example 1
    assert solution.findCenter([[1, 2], [2, 3], [4, 2]]) == 2
    # Example 2
    assert solution.findCenter([[1, 2], [5, 1], [1, 3], [1, 4]]) == 1


def test_find_center_trivial(solution):
    # Minimal star with 3 nodes; center is the common node.
    assert solution.findCenter([[1, 2], [1, 3]]) == 1
