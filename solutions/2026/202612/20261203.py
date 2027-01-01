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
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Build graphs: item graph only for same-group deps, group graph for cross-group.
        # Use sets for group edges to avoid multi-edges.
        item_graph = [[] for _ in range(n)]
        item_indegree = [0] * n
        group_graph = [set() for _ in range(m)]
        group_indegree = [0] * m
        items_by_group = [[] for _ in range(m)]

        for i in range(n):
            g = group[i]
            items_by_group[g].append(i)
            for prev in before_items[i]:
                pg = group[prev]
                if g == pg:
                    # Intra-group dependency.
                    item_graph[prev].append(i)
                    item_indegree[i] += 1
                else:
                    # Inter-group dependency, unique.
                    if g not in group_graph[pg]:
                        group_graph[pg].add(g)
                        group_indegree[g] += 1

        # Topological sort helper using Kahn's algorithm.
        def topo_sort(graph, indegree, nodes):
            queue = deque(node for node in nodes if indegree[node] == 0)
            order = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for neighbor in graph[node]:
                    indegree[neighbor] -= 1
                    if indegree[neighbor] == 0:
                        queue.append(neighbor)
            return order if len(order) == len(nodes) else []

        # Sort groups.
        group_order = topo_sort(group_graph, group_indegree, range(m))
        if not group_order:
            return []

        # For each group, sort items using prebuilt item graph (only intra edges).
        result = []
        for g in group_order:
            group_items = items_by_group[g]
            if not group_items:
                continue
            item_order = topo_sort(item_graph, item_indegree, group_items)
            if not item_order:
                return []
            result.extend(item_order)

        return result

    sortItems = sort_items
