# https://leetcode.com/problems/first-bad-version/


class Solution:
    """278. First Bad Version

    You are a product manager and currently leading a team to develop a new product.
    Unfortunately, the latest version of your product fails the quality check. Since
    each version is developed based on the previous version, all the versions after a
    bad version are also bad.

    Suppose you have `n` versions `[1, 2, ..., n]` and you want to find out the first
    bad one, which causes all the following ones to be bad.

    You are given an API `bool isBadVersion(version)` which returns whether `version` is
    bad. Implement a function to find the first bad version. You should minimize the
    number of calls to the API.

    Constraints:

    * `1 <= bad <= n <= 231 - 1`

    The isBadVersion API is already defined for you.

        def isBadVersion(version: int) -> bool:"""

    def first_bad_version(self, n: int) -> int:
        # Binary search for the leftmost bad version.
        # Versions are monotonic: once bad, all later versions are bad.
        left = 1
        right = n
        while left < right:
            # Avoid potential overflow in other languages; safe in Python.
            mid = left + (right - left) // 2
            if isBadVersion(mid):
                # mid is bad; first bad is at or before mid.
                right = mid
            else:
                # mid is good; first bad is after mid.
                left = mid + 1
        return left

    firstBadVersion = first_bad_version
