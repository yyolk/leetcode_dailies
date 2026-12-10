# https://leetcode.com/problems/valid-arrangement-of-pairs/

from collections import defaultdict


class Solution:
    """2097. Valid Arrangement of Pairs

    You are given a 0-indexed 2D integer array pairs where pairs[i] = [start_i,
    end_i]. An arrangement of pairs is valid if for every index i where
    1 <= i < pairs.length, we have end_{i-1} == start_i.

    Return any valid arrangement of pairs.

    Note: The inputs will be generated such that there exists a valid
    arrangement of pairs.

    Constraints:

    * 1 <= pairs.length <= 10**5
    * pairs[i].length == 2
    * 0 <= start_i, end_i <= 10**9
    * start_i != end_i
    * No two pairs are exactly the same.
    * There exists a valid arrangement of pairs.
    """

    def valid_arrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        # Build directed graph (edge list per node) and degree counts.
        graph: dict[int, list[int]] = defaultdict(list)
        in_degree: dict[int, int] = defaultdict(int)
        out_degree: dict[int, int] = defaultdict(int)
        for start, end in pairs:
            graph[start].append(end)
            out_degree[start] += 1
            in_degree[end] += 1

        # Start at the unique node with out = in + 1, else any node.
        start_node = pairs[0][0]
        for node in out_degree:
            if out_degree[node] == in_degree[node] + 1:
                start_node = node
                break

        # Hierholzer's algorithm for Eulerian path (reverse post-order).
        path: list[int] = []
        stack = [start_node]
        while stack:
            while graph[stack[-1]]:
                stack.append(graph[stack[-1]].pop())
            path.append(stack.pop())

        # Reverse to get the forward path, then pair consecutive nodes.
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]

    validArrangement = valid_arrangement
