# https://leetcode.com/problems/sum-of-subarray-ranges/


class Solution:
    """2104. Sum of Subarray Ranges

    You are given an integer array `nums`. The **range** of a subarray of `nums` is the
    difference between the largest and smallest element in the subarray.

    Return *the **sum of all** subarray ranges of* `nums`*.*

    A subarray is a contiguous **non-empty** sequence of elements within an array.

    Constraints:

    * `1 <= nums.length <= 1000`

    * `-10**9 <= nums[i] <= 10**9`
    """

    def sub_array_ranges(self, nums: list[int]) -> int:
        n = len(nums)

        def sum_of_subarray_extremes(is_max: bool) -> int:
            total = 0
            stack: list[int] = []
            # Process every index plus a virtual sentinel at the end.
            for right in range(n + 1):
                # Pop while the current element is a stricter extreme.
                while stack and (
                    right == n
                    or (is_max and nums[stack[-1]] < nums[right])
                    or (not is_max and nums[stack[-1]] > nums[right])
                ):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    # Count subarrays where nums[mid] is the max or min.
                    count = (mid - left) * (right - mid)
                    total += nums[mid] * count
                if right < n:
                    stack.append(right)
            return total

        # Range sum = sum of all subarray maxes - sum of all subarray mins.
        return sum_of_subarray_extremes(True) - sum_of_subarray_extremes(False)

    subArrayRanges = sub_array_ranges
