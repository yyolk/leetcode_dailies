# https://leetcode.com/problems/product-of-the-last-k-numbers/


class ProductOfNumbers:
    """1352. Product of the Last K Numbers

    Design an algorithm that accepts a stream of integers and retrieves the
    product of the last `k` integers of the stream.

    Implement the `ProductOfNumbers` class:

    - ProductOfNumbers() initializes the object with an empty stream.
    - add(int num) appends the integer num to the stream.
    - getProduct(int k) returns the product of the last k numbers in the
      current list. You can assume that always the current list has at least
      k numbers.

    The test cases are generated so that, at any time, the product of any
    contiguous sequence of numbers will fit into a single 32-bit integer
    without overflowing.
    """

    def __init__(self) -> None:
        # Prefix products start with 1 (empty product).
        # A zero resets the list so products after the zero start fresh.
        self.prefix: list[int] = [1]

    def add(self, num: int) -> None:
        # Zero invalidates all prior products that would include it.
        if num == 0:
            self.prefix = [1]
        else:
            # Extend the running product from the last non-zero segment.
            self.prefix.append(self.prefix[-1] * num)

    def get_product(self, k: int) -> int:
        # If k reaches back to or past the last zero, the product is zero.
        # len(prefix) == numbers_since_last_zero + 1.
        if k >= len(self.prefix):
            return 0
        # Product of last k numbers = latest prefix / prefix before those k.
        return self.prefix[-1] // self.prefix[-k - 1]

    # Alias the original camelCase name to the snake_case implementation.
    getProduct = get_product
