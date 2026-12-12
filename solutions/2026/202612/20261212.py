# https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/


class Solution:
    """3732. Maximum Product of Three Elements After One Replacement

    You are given an integer array nums.

    You must replace exactly one element in the array with any integer
    value in the range [-10**5, 10**5] (inclusive).

    After performing this single replacement, determine the maximum
    possible product of any three elements at distinct indices from the
    modified array.

    Return an integer denoting the maximum product achievable.

    Constraints:
    * 3 <= nums.length <= 10**5
    * -10**5 <= nums[i] <= 10**5
    """

    def max_product(self, nums: list[int]) -> int:
        """Return the max product of three elements after one replacement.

        The optimum is always the product of the two largest absolute
        values times 10**5, with the replacement supplying the sign.
        """
        # Track the two largest absolute values in a single pass.
        largest_abs = second_largest_abs = 0
        for num in nums:
            abs_num = abs(num)
            if abs_num > largest_abs:
                second_largest_abs = largest_abs
                largest_abs = abs_num
            elif abs_num > second_largest_abs:
                second_largest_abs = abs_num
        return largest_abs * second_largest_abs * 10**5

    maxProduct = max_product
