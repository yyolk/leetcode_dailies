# https://leetcode.com/problems/bulb-switcher/
import math


class Solution:
    """319. Bulb Switcher

    There are `n` bulbs that are initially off. You first turn on all the bulbs, then
    you turn off every second bulb.

    On the third round, you toggle every third bulb (turning on if it's off or turning
    off if it's on). For the `ith` round, you toggle every `i` bulb. For the `nth`
    round, you only toggle the last bulb.

    Return *the number of bulbs that are on after `n` rounds*.

    Constraints:

    * `0 <= n <= 109`"""

    def bulb_switch(self, n: int) -> int:
        # Only perfect squares have an odd number of factors, so they remain on.
        # The count of perfect squares <= n is floor(sqrt(n)).
        return math.isqrt(n)

    bulbSwitch = bulb_switch
