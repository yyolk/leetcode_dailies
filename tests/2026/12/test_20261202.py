def test_smallest_string_with_swaps_examples(solution):
    assert (
        solution.smallestStringWithSwaps("dcab", [[0, 3], [1, 2]]) == "bacd"
    )
    assert (
        solution.smallestStringWithSwaps(
            "dcab", [[0, 3], [1, 2], [0, 2]]
        )
        == "abcd"
    )
    assert (
        solution.smallestStringWithSwaps("cba", [[0, 1], [1, 2]]) == "abc"
    )
