# https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/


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
        """...

        Proposed solution ...

        Args:
            nums (list of int): ...
            cost (list of int): ...
            k (int): ...

        Returns:
            int: ..."""
        ...

    minimumCost = minimum_cost
