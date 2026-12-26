# https://leetcode.com/problems/toggle-light-bulbs/


class Solution:
    """3842. Toggle Light Bulbs

    You are given an array `bulbs` of integers between 1 and 100.

    There are 100 light bulbs numbered from 1 to 100. All of them are switched off
    initially.

    For each element `bulbs[i]` in the array `bulbs`:

    * If the `bulbs[i]th` light bulb is currently off, switch it on.

    * Otherwise, switch it off.

    Return the list of integers denoting the light bulbs that are on in the end,
    **sorted** in **ascending** order. If no bulb is on, return an empty list.

    Constraints:

    * `1 <= bulbs.length <= 100`

    * `1 <= bulbs[i] <= 100`"""

    def toggle_light_bulbs(self, bulbs: list[int]) -> list[int]:
        # Track on/off state for bulbs 1..100 (index 0 unused).
        on = [False] * 101
        for bulb in bulbs:
            # Toggle the current state of this bulb.
            on[bulb] = not on[bulb]
        # Return the sorted list of bulbs that remain on.
        return [i for i in range(1, 101) if on[i]]

    toggleLightBulbs = toggle_light_bulbs
