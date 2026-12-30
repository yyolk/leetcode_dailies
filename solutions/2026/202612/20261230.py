# https://leetcode.com/problems/kth-distinct-string-in-an-array/

from collections import Counter


class Solution:
    """2053. Kth Distinct String in an Array

    A distinct string is a string that is present only once in an array.

    Given an array of strings arr, and an integer k, return the kth distinct
    string present in arr. If there are fewer than k distinct strings, return
    an empty string "".

    Note that the strings are considered in the order in which they appear in
    the array.
    """

    def kth_distinct(self, arr: list[str], k: int) -> str:
        # Count frequency of each string.
        counts = Counter(arr)
        # Walk in original order; decrement k for each unique string.
        for s in arr:
            if counts[s] == 1:
                k -= 1
                if k == 0:
                    return s
        return ""

    kthDistinct = kth_distinct
