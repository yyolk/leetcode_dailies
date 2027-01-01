# https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/


class Solution:
    """1203. Sort Items by Groups Respecting Dependencies

    There are `n` items each belonging to zero or one of `m` groups where `group[i]` is
    the group that the `i`-th item belongs to and it's equal to `-1` if the `i`-th item
    belongs to no group. The items and the groups are zero indexed. A group can have no
    item belonging to it.

    Return a sorted list of the items such that:

    * The items that belong to the same group are next to each other in the sorted list.

    * There are some relations between these items where `before_items[i]` is a list
    containing all the items that should come before the `i`-th item in the sorted array
    (to the left of the `i`-th item).

    Return any solution if there is more than one solution and return an **empty list**
    if there is no solution.

    Constraints:

    * `1 <= m <= n <= 3 * 104`

    * `group.length == before_items.length == n`

    * `-1 <= group[i] <= m - 1`

    * `0 <= before_items[i].length <= n - 1`

    * `0 <= before_items[i][j] <= n - 1`

    * `i != before_items[i][j]`

    * `before_items[i]`does not contain duplicates elements."""

    def sort_items(
        self, n: int, m: int, group: list[int], before_items: list[list[int]]
    ) -> list[int]:
        """...

        Proposed solution ...

        Args:
            n (int): ...
            m (int): ...
            group (list of int): ...
            before_items (list of list of int): ...

        Returns:
            list of int: ..."""
        ...

    sortItems = sort_items
