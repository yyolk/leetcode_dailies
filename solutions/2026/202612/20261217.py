# https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/


class Solution:
    """3872. Longest Arithmetic Sequence After Changing At Most One Element

    You are given an integer array `nums`.

    A subarray is **arithmetic** if the difference between consecutive elements in
    the subarray is constant.

    You can replace **at most one** element in `nums` with any **integer**. Then,
    you select an arithmetic subarray from `nums`.

    Return an integer denoting the **maximum** length of the arithmetic subarray
    you can select.

    Constraints:

    * `4 <= nums.length <= 10**5`

    * `1 <= nums[i] <= 10**5`
    """

    def longest_arithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        # Adjacent differences.
        diffs = [0] * n
        for i in range(1, n):
            diffs[i] = nums[i] - nums[i - 1]
        # f[i]: longest arithmetic ending at i.
        f = [2] * n
        f[0] = 1
        for i in range(2, n):
            if diffs[i] == diffs[i - 1]:
                f[i] = f[i - 1] + 1
        # g[i]: longest arithmetic starting at i.
        g = [2] * n
        g[n - 1] = 1
        for i in range(n - 3, -1, -1):
            if diffs[i + 1] == diffs[i + 2]:
                g[i] = g[i + 1] + 1
        # Minimum 3 is always achievable for n >= 4 by changing one element.
        ans = 3
        for i in range(n):
            # Existing runs without change.
            ans = max(ans, f[i], g[i])
            # Extend left run by changing i.
            if i > 0:
                ans = max(ans, f[i - 1] + 1)
            # Extend right run by changing i.
            if i + 1 < n:
                ans = max(ans, g[i + 1] + 1)
            # Bridge left and right through a changed i.
            if 0 < i < n - 1:
                span = nums[i + 1] - nums[i - 1]
                if span % 2 == 0:
                    d = span // 2
                    # Core triple: nums[i-1], changed, nums[i+1].
                    length = 3
                    if i > 1 and d == diffs[i - 1]:
                        length += f[i - 1] - 1
                    if i < n - 2 and d == diffs[i + 2]:
                        length += g[i + 1] - 1
                    ans = max(ans, length)
        return ans

    longestArithmetic = longest_arithmetic
