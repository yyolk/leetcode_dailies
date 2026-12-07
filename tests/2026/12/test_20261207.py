def test_minimum_buckets_examples(solution):
    # Official Example 1.
    assert solution.minimumBuckets("H..H") == 2

    # Official Example 2.
    assert solution.minimumBuckets(".H.H.") == 1

    # Official Example 3.
    assert solution.minimumBuckets(".HHH.") == -1
