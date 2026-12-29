def test_max_profit_examples(solution):
    # Official Example 1.
    assert solution.maxProfit(2, [[0, 1]], [2, 3]) == 8

    # Official Example 2.
    assert solution.maxProfit(3, [[0, 1], [0, 2]], [1, 6, 3]) == 25


def test_max_profit_trivial(solution):
    # Single node at position 1.
    assert solution.maxProfit(1, [], [5]) == 5
    # No edges: place higher scores later.
    assert solution.maxProfit(3, [], [1, 2, 3]) == 14
