# https://leetcode.com/problems/minimum-average-difference/


class Solution:
    """2256. Minimum Average Difference

    You are given a 0-indexed integer array nums of length n.

    The average difference of the index i is the absolute difference
    between the average of the first i + 1 elements of nums and the
    average of the last n - i - 1 elements. Both averages should be
    rounded down to the nearest integer.

    Return the index with the minimum average difference. If there are
    multiple such indices, return the smallest one.

    Note:

    - The absolute difference of two numbers is the absolute value of
      their difference.

    - The average of n elements is the sum of the n elements divided
      (integer division) by n.

    - The average of 0 elements is considered to be 0.

    Constraints:

    - 1 <= nums.length <= 10**5

    - 0 <= nums[i] <= 10**5
    """

    def minimum_average_difference(self, nums: list[int]) -> int:
        # Maintain running left sum; total is the initial right sum.
        total = sum(nums)
        n = len(nums)
        left_sum = 0
        min_diff = float("inf")
        result = 0

        for i in range(n):
            left_sum += nums[i]
            right_sum = total - left_sum
            left_avg = left_sum // (i + 1)
            # Empty right side has average 0.
            right_avg = 0 if i == n - 1 else right_sum // (n - i - 1)
            diff = abs(left_avg - right_avg)
            # Track the leftmost minimum.
            if diff < min_diff:
                min_diff = diff
                result = i

        return result

    minimumAverageDifference = minimum_average_difference
