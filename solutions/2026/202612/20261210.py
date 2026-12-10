# https://leetcode.com/problems/replace-elements-in-an-array/


class Solution:
    """2295. Replace Elements in an Array

    You are given a **0-indexed** array `nums` that consists of `n` **distinct**
    positive integers. Apply `m` operations to this array, where in the `ith`
    operation you replace the number `operations[i][0]` with `operations[i][1]`.

    It is guaranteed that in the `ith` operation:

    * `operations[i][0]` **exists** in `nums`.

    * `operations[i][1]` does **not** exist in `nums`.

    Return *the array obtained after applying all the operations*.

    Constraints:

    * `n == nums.length`

    * `m == operations.length`

    * `1 <= n, m <= 105`

    * All the values of `nums` are **distinct**.

    * `operations[i].length == 2`

    * `1 <= nums[i], operations[i][0], operations[i][1] <= 106`

    * `operations[i][0]` will exist in `nums` when applying the `ith` operation.

    * `operations[i][1]` will not exist in `nums` when applying the `ith`
      operation.
    """

    def array_change(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # Map each value to its current index for O(1) lookups and updates.
        pos = {num: i for i, num in enumerate(nums)}
        for x, y in operations:
            # Replace x with y at the stored index and update the map.
            i = pos[x]
            nums[i] = y
            del pos[x]
            pos[y] = i
        return nums

    arrayChange = array_change
