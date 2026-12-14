# https://leetcode.com/problems/count-fertile-pyramids-in-a-land/


class Solution:
    """2088. Count Fertile Pyramids in a Land

    Count the total number of pyramidal and inverse pyramidal plots
    in a binary grid of fertile (1) and barren (0) land.

    A pyramidal plot has an apex at the top, expanding downward with
    increasing width. An inverse one has the apex at the bottom.

    Plots must have height greater than 1 (more than one cell).
    """

    def count_pyramids(self, grid: list[list[int]]) -> int:
        if not grid or not grid[0]:
            return 0
        rows = len(grid)
        cols = len(grid[0])
        # dp[i][j] is one less than the max height of a pyramid with apex
        # at (i, j). A single fertile cell is 0; barren is -1.
        dp = [[0] * cols for _ in range(rows)]
        total = 0

        # Upright pyramids: scan from bottom row upward.
        for r in range(rows - 1, -1, -1):
            for c in range(cols):
                if grid[r][c] == 0:
                    dp[r][c] = -1
                elif r == rows - 1 or c == 0 or c == cols - 1:
                    # Boundary fertile cells can only form height-1 (invalid).
                    dp[r][c] = 0
                else:
                    # Max height limited by the three supporting cells below.
                    below_min = min(
                        dp[r + 1][c - 1],
                        dp[r + 1][c],
                        dp[r + 1][c + 1],
                    )
                    dp[r][c] = below_min + 1
                    total += dp[r][c]

        # Inverse pyramids: scan from top row downward, reusing the dp table.
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    dp[r][c] = -1
                elif r == 0 or c == 0 or c == cols - 1:
                    dp[r][c] = 0
                else:
                    # Max height limited by the three supporting cells above.
                    above_min = min(
                        dp[r - 1][c - 1],
                        dp[r - 1][c],
                        dp[r - 1][c + 1],
                    )
                    dp[r][c] = above_min + 1
                    total += dp[r][c]

        return total

    countPyramids = count_pyramids
