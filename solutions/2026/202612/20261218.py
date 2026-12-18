# https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/

from functools import cache


class Solution:
    """3500. Minimum Cost to Divide Array Into Subarrays

    You are given two integer arrays, `nums` and `cost`, of the same size, and an
    integer `k`.

    You can divide `nums` into subarrays. The cost of the `ith` subarray consisting of
    elements `nums[l..r]` is:

    * `(nums[0] + nums[1] + ... + nums[r] + k * i) * (cost[l] + cost[l + 1] + ... +
    cost[r])`.

    **Note** that `i` represents the order of the subarray: 1 for the first subarray, 2
    for the second, and so on.

    Return the **minimum** total cost possible from any valid division.

    Constraints:

    * `1 <= nums.length <= 1000`

    * `cost.length == nums.length`

    * `1 <= nums[i], cost[i] <= 1000`

    * `1 <= k <= 1000`"""

    def minimum_cost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        # Prefix sums: pa[i] = sum(nums[0..i-1]), pc similarly for cost.
        pa = [0] * (n + 1)
        pc = [0] * (n + 1)
        for i in range(n):
            pa[i + 1] = pa[i] + nums[i]
            pc[i + 1] = pc[i] + cost[i]

        # dp(i) = min cost for the suffix starting at index i.
        # The k * order term is rewritten as k * remaining cost sum per segment.
        @cache
        def dp(i: int) -> int:
            if i == n:
                return 0
            ans = float("inf")
            for j in range(i, n):
                # Segment [i..j]: base * cost_sum + k * total_remaining_cost
                cand = pa[j + 1] * (pc[j + 1] - pc[i])
                cand += k * (pc[n] - pc[i])
                cand += dp(j + 1)
                if cand < ans:
                    ans = cand
            return ans

        return dp(0)

    minimumCost = minimum_cost
