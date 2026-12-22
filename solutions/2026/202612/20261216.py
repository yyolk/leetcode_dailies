# https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/


class Solution:
    """3738. Longest Non-Decreasing Subarray After Replacing at Most One Element

    You are given an integer array `nums`.

    You are allowed to replace **at most** one element in the array with any other
    integer value of your choice.

    Return the length of the **longest non-decreasing subarray** that can be obtained
    after performing at most one replacement.

    An array is said to be **non-decreasing** if each element is greater than or equal
    to its previous one (if it exists).

    Constraints:

    * `1 <= nums.length <= 105`

    * `-109 <= nums[i] <= 109`
    """

    def longest_subarray(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0
        # Longest non-decreasing ending at each index (no replacements).
        left = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1
        # Longest non-decreasing starting at each index.
        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1
        # Base: no replacements needed.
        res = max(left)
        # Consider replacing each possible position.
        for j in range(n):
            len_left = left[j - 1] if j > 0 else 0
            len_right = right[j + 1] if j < n - 1 else 0
            if j > 0 and j < n - 1 and nums[j - 1] <= nums[j + 1]:
                # Can join left and right by choosing a suitable replacement value.
                candidate = len_left + 1 + len_right
            else:
                # Can extend only one side.
                candidate = max(len_left + 1, 1 + len_right)
            if candidate > res:
                res = candidate
        return res

    longestSubarray = longest_subarray
