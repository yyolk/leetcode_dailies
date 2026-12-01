# https://leetcode.com/problems/ugly-number-iii/

import math


class Solution:
    """1201. Ugly Number III

    An ugly number is a positive integer that is divisible by a, b, or c.

    Given four integers n, a, b, and c, return the nth ugly number.

    Constraints:

    * 1 <= n, a, b, c <= 10^9
    * 1 <= a * b * c <= 10^18
    * It is guaranteed that the result will be in range [1, 2 * 10^9].
    """

    def nth_ugly_number(self, n: int, a: int, b: int, c: int) -> int:
        """Find the nth ugly number via binary search + inclusion-exclusion.

        Args:
            n (int): The desired position of the ugly number.
            a (int): First divisor.
            b (int): Second divisor.
            c (int): Third divisor.

        Returns:
            int: The nth ugly number.
        """
        # Compute LCMs once for the inclusion-exclusion formula.
        def lcm(x: int, y: int) -> int:
            return x * y // math.gcd(x, y)

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        def count(x: int) -> int:
            # Count of numbers <= x divisible by a, b, or c.
            return (
                x // a
                + x // b
                + x // c
                - x // ab
                - x // bc
                - x // ac
                + x // abc
            )

        # Binary search the smallest x that has at least n ugly numbers <= x.
        left = 1
        right = 2 * 10**9
        while left < right:
            mid = (left + right) // 2
            if count(mid) >= n:
                right = mid
            else:
                left = mid + 1
        return left

    nthUglyNumber = nth_ugly_number
