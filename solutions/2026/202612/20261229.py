# https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/


class Solution:
    """3530. Maximum Profit from Valid Topological Order in DAG

    You are given a **Directed Acyclic Graph (DAG)** with `n` nodes labeled from `0` to
    `n - 1`, represented by a 2D array `edges`, where `edges[i] = [ui, vi]` indicates a
    directed edge from node `ui` to `vi`. Each node has an associated **score** given in
    an array `score`, where `score[i]` represents the score of node `i`.

    You must process the nodes in a **valid topological order**. Each node is assigned a
    **1-based position** in the processing order.

    The **profit** is calculated by summing up the product of each node's score and its
    position in the ordering.

    Return the **maximum** possible profit achievable with an optimal topological order.

    A **topological order** of a DAG is a linear ordering of its nodes such that for
    every directed edge `u → v`, node `u` comes before `v` in the ordering.

    Constraints:

    * `1 <= n == score.length <= 22`

    * `1 <= score[i] <= 105`

    * `0 <= edges.length <= n * (n - 1) / 2`

    * `edges[i] == [ui, vi]` denotes a directed edge from `ui` to `vi`.

    * `0 <= ui, vi < n`

    * `ui != vi`

    * The input graph is **guaranteed** to be a **DAG**.

    * There are no duplicate edges.
    """

    def max_profit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        # Bitmask of nodes that must precede each node.
        need = [0] * n
        for u, v in edges:
            need[v] |= 1 << u

        # dp[mask] holds the maximum profit for the subset of nodes in the mask.
        size = 1 << n
        dp = [-1] * size
        dp[0] = 0

        for mask in range(size):
            if dp[mask] == -1:
                continue
            # 1-based position for the next node.
            pos = mask.bit_count() + 1
            for i in range(n):
                # Skip if already placed or prerequisites unmet.
                if (mask & (1 << i)) == 0 and (mask & need[i]) == need[i]:
                    new_mask = mask | (1 << i)
                    profit = dp[mask] + pos * score[i]
                    if profit > dp[new_mask]:
                        dp[new_mask] = profit

        return dp[size - 1]

    maxProfit = max_profit
