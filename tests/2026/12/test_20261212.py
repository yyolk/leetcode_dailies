def test_max_product_examples(solution):
    # Official Example 1.
    assert solution.maxProduct([-5, 7, 0]) == 3500000

    # Official Example 2.
    assert solution.maxProduct([-4, -2, -1, -3]) == 1200000

    # Official Example 3.
    assert solution.maxProduct([0, 10, 0]) == 0
