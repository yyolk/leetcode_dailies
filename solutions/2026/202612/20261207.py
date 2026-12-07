# https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/


class Solution:
    """2086. Minimum Number of Food Buckets to Feed the Hamsters

    You are given a **0-indexed** string `hamsters` where `hamsters[i]` is either:

    * `'H'` indicating that there is a hamster at index `i`, or

    * `'.'` indicating that index `i` is empty.

    You will add some number of food buckets at the empty indices in order to feed the
    hamsters. A hamster can be fed if there is at least one food bucket to its left or
    to its right. More formally, a hamster at index `i` can be fed if you place a food
    bucket at index `i - 1` **and/or** at index `i + 1`.

    Return *the minimum number of food buckets you should **place at empty indices** to
    feed all the hamsters or* `-1` *if it is impossible to feed all of them*.

    Constraints:

    * `1 <= hamsters.length <= 105`

    * `hamsters[i]` is either`'H'` or `'.'`."""

    def minimum_buckets(self, hamsters: str) -> int:
        """...

        Proposed solution ...

        Args:
            hamsters (str): ...

        Returns:
            int: ..."""
        ...

    minimumBuckets = minimum_buckets
