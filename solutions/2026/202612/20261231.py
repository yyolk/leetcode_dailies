# https://leetcode.com/problems/find-center-of-star-graph/


class Solution:
    """1791. Find Center of Star Graph

    There is an undirected **star** graph consisting of `n` nodes labeled from `1` to
    `n`. A star graph is a graph where there is one **center** node and **exactly** `n -
    1` edges that connect the center node with every other node.

    You are given a 2D integer array `edges` where each `edges[i] = [ui, vi]` indicates
    that there is an edge between the nodes `ui` and `vi`. Return the center of the
    given star graph.

    Constraints:

    * `3 <= n <= 105`

    * `edges.length == n - 1`

    * `edges[i].length == 2`

    * `1 <= ui, vi <= n`

    * `ui != vi`

    * The given `edges` represent a valid star graph.
    """

    def find_center(self, edges: list[list[int]]) -> int:
        """Return the center node of the star graph.

        The center is the only node that appears in more than one edge.
        Any two edges share exactly the center node.
        """
        # Check the first two edges; their common node is the center.
        u, v = edges[0]
        if u == edges[1][0] or u == edges[1][1]:
            return u
        return v

    findCenter = find_center
