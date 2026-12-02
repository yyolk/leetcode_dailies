def test_friend_requests_examples(solution):
    # Example 1
    assert solution.friendRequests(3, [[0, 1]], [[0, 2], [2, 1]]) == [True, False]

    # Example 2
    assert solution.friendRequests(3, [[0, 1]], [[1, 2], [0, 2]]) == [True, False]

    # Example 3
    assert solution.friendRequests(
        5, [[0, 1], [1, 2], [2, 3]], [[0, 4], [1, 2], [3, 1], [3, 4]]
    ) == [True, False, True, False]
