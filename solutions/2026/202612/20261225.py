# https://leetcode.com/problems/bulb-switcher-ii/


class Solution:
    """672. Bulb Switcher II

    There is a room with `n` bulbs labeled from `1` to `n` that all are turned on
    initially, and **four buttons** on the wall. Each of the four buttons has a
    different functionality where:

    * **Button 1:** Flips the status of all the bulbs.

    * **Button 2:** Flips the status of all the bulbs with even labels (i.e., `2, 4,
    ...`).

    * **Button 3:** Flips the status of all the bulbs with odd labels (i.e., `1, 3,
    ...`).

    * **Button 4:** Flips the status of all the bulbs with a label `j = 3k + 1` where `k
    = 0, 1, 2, ...` (i.e., `1, 4, 7, 10, ...`).

    You must make **exactly** `presses` button presses in total. For each press, you may
    pick **any** of the four buttons to press.

    Given the two integers `n` and `presses`, return *the number of **different possible
    statuses** after performing all* `presses` *button presses*.

    Constraints:

    * `1 <= n <= 1000`

    * `0 <= presses <= 1000`"""

    def flip_lights(self, n: int, presses: int) -> int:
        """Return the number of distinct bulb configurations.

        Only the first three bulbs need consideration because later bulbs are
        determined by the first three. Presses of the same button cancel in
        pairs, so only the parity of each button and the total count matter.
        """
        # Later bulbs repeat patterns from the first three.
        n = min(n, 3)
        # Zero presses leaves the single initial state.
        if presses == 0:
            return 1
        # One press yields a different count for each n.
        if presses == 1:
            return [2, 3, 4][n - 1]
        # Two presses.
        if presses == 2:
            return [2, 4, 7][n - 1]
        # Three or more presses saturate the reachable states.
        return [2, 4, 8][n - 1]

    flipLights = flip_lights
