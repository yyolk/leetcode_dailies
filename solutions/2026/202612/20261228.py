# https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/


class Solution:
    """3964. Minimum Lights to Illuminate a Road

    You are given an integer array `lights` of length `n`, representing positions 0
    through `n - 1` on a road.

    For each position `i`:

    * If `lights[i] = v`, where `v > 0`, there is a working bulb at position `i` that
    **illuminates** every position from `max(0, i - v)` to `min(n - 1, i + v)`,
    inclusive.

    * If `lights[i] = 0`, there is no working bulb at position `i`.

    A position is **visible** if it is illuminated by **at least** one working bulb.

    You may install **additional** bulbs at **any** positions. Each additional bulb
    installed at position `j` **illuminates** positions from `max(0, j - 1)` to `min(n -
    1, j + 1)`, inclusive.

    Return the minimum number of additional bulbs required to make **every** position on
    the road visible.

    Constraints:

    * `1 <= n == lights.length <= 105`

    * `0 <= lights[i] <= n`
    """

    def min_lights(self, lights: list[int]) -> int:
        n = len(lights)
        # Difference array to mark coverage from existing working bulbs.
        diff = [0] * (n + 1)
        for i, radius in enumerate(lights):
            if radius > 0:
                left = max(0, i - radius)
                right = min(n - 1, i + radius)
                diff[left] += 1
                if right + 1 <= n:
                    diff[right + 1] -= 1

        # Sweep to find contiguous unlit intervals and cover each with radius-1 bulbs.
        # Each additional bulb covers at most 3 positions, so ceil(length / 3).
        ans = 0
        coverage = 0
        unlit = 0
        for i in range(n):
            coverage += diff[i]
            if coverage == 0:
                unlit += 1
            else:
                if unlit:
                    ans += (unlit + 2) // 3
                    unlit = 0
        if unlit:
            ans += (unlit + 2) // 3
        return ans

    minLights = min_lights
