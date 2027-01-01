# https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/

from collections import deque


class Solution:
    """1203. Sort Items by Groups Respecting Dependencies

    There are `n` items each belonging to zero or one of `m` groups where
    `group[i]` is the group that the `i`-th item belongs to and it's equal to
    `-1` if the `i`-th item belongs to no group. The items and the groups are
    zero indexed. A group can have no item belonging to it.

    Return a sorted list of the items such that:

    * The items that belong to the same group are next to each other in the
    sorted list.

    * There are some relations between these items where `before_items[i]` is a
    list containing all the items that should come before the `i`-th item in
    the sorted array (to the left of the `i`-th item).

    Return any solution if there is more than one solution and return an
    **empty list** if there is no solution.

    Constraints:

    * `1 <= m <= n <= 3 * 10^4`

    * `group.length == before_items.length == n`

    * `-1 <= group[i] <= m - 1`

    * `0 <= before_items[i].length <= n - 1`

    * `0 <= before_items[i][j] <= n - 1`

    * `i != before_items[i][j]`

    * `before_items[i]` does not contain duplicate elements.
    """

    def sort_items(
        self, n: int, m: int, group: list[int], before_items: list[list[int]]
    ) -> list[int]:
        # Assign unique groups to items that belong to no group.
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1

        # Build item and group dependency graphs and in-degrees.
        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(group_id)]
        item_indegree = [0] * n
        group_indegree = [0] * group_id
        for i in range(n):
            for prev in before_items[i]:
                # Item dependency: prev must come before i.
                item_graph[prev].append(i)
                item_indegree[i] += 1
                # Group dependency if different groups.
                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # Topological sort helper using Kahn's algorithm.
        def topo_sort(
            graph: list[list[int]], indegree: list[int], nodes: list[int]
        ) -> list[int]:
            queue = deque(node for node in nodes if indegree[node] == 0)
            order = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for neighbor in graph[node]:
                    indegree[neighbor] -= 1
                    if indegree[neighbor] == 0:
                        queue.append(neighbor)
            # Return order only if all nodes processed (no cycle).
            return order if len(order) == len(nodes) else []

        # Sort groups first to respect inter-group dependencies.
        group_order = topo_sort(
            group_graph, group_indegree, list(range(group_id))
        )
        if not group_order:
            return []

        # Collect items per group.
        items_by_group = [[] for _ in range(group_id)]
        for i in range(n):
            items_by_group[group[i]].append(i)

        # For each group in order, sort its items respecting intra-group deps.
        result = []
        for g in group_order:
            group_items = items_by_group[g]
            if not group_items:
                continue
            # Build local graph for items in this group only.
            local_graph = [[] for _ in range(n)]
            local_indegree = [0] * n
            for i in group_items:
                for prev in before_items[i]:
                    if group[prev] == g:
                        local_graph[prev].append(i)
                        local_indegree[i] += 1
            item_order = topo_sort(local_graph, local_indegree, group_items)
            if not item_order:
                return []
            result.extend(item_order)

        return result

    sortItems = sort_items
