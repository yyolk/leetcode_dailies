# https://leetcode.com/problems/find-all-groups-of-farmland/


class Solution:
    """1992. Find All Groups of Farmland

    You are given a 0-indexed m x n binary matrix land where a 0 represents a
    hectare of forested land and a 1 represents a hectare of farmland.

    Designated rectangular areas of hectares that consist entirely of farmland
    are called groups. No two groups are adjacent (not four-directionally
    adjacent).

    Find the top-left and bottom-right corners of each group as [r1, c1, r2, c2].

    Return a 2D array of these for each group in any order. Empty if none.

    Constraints:
    m == land.length, n == land[i].length
    1 <= m, n <= 300
    land consists of only 0's and 1's.
    Groups are rectangular in shape.
    """

    def find_farmland(self, land: list[list[int]]) -> list[list[int]]:
        if not land or not land[0]:
            return []
        rows = len(land)
        cols = len(land[0])
        groups = []
        for r in range(rows):
            for c in range(cols):
                # Only process the top-left corner of a potential group.
                if (
                    land[r][c] == 1
                    and (r == 0 or land[r - 1][c] == 0)
                    and (c == 0 or land[r][c - 1] == 0)
                ):
                    # Expand right to find the right boundary.
                    c2 = c
                    while c2 + 1 < cols and land[r][c2 + 1] == 1:
                        c2 += 1
                    # Expand down to find the bottom boundary.
                    r2 = r
                    while r2 + 1 < rows and land[r2 + 1][c] == 1:
                        r2 += 1
                    # Rectangle is solid due to problem guarantees.
                    groups.append([r, c, r2, c2])
        return groups

    findFarmland = find_farmland
