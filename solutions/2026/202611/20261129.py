# https://leetcode.com/problems/process-restricted-friend-requests/


class Solution:
    """2076. Process Restricted Friend Requests

    You are given an integer n indicating the number of people in a network.
    Each person is labeled from 0 to n - 1.

    You are also given a 0-indexed 2D integer array restrictions, where
    restrictions[i] = [xi, yi] means that person xi and person yi cannot
    become friends, either directly or indirectly through other people.

    Initially, no one is friends with each other. You are given a list of
    friend requests as a 0-indexed 2D integer array requests, where
    requests[j] = [uj, vj] is a friend request between person uj and person
    vj.

    A friend request is successful if uj and vj can be friends. Each friend
    request is processed in the given order (i.e., requests[j] occurs before
    requests[j + 1]), and upon a successful request, uj and vj become direct
    friends for all future friend requests.

    Return a boolean array result, where each result[j] is true if the jth
    friend request is successful or false if it is not.

    Note: If uj and vj are already direct friends, the request is still
    successful.

    Constraints:

    * 2 <= n <= 1000
    * 0 <= restrictions.length <= 1000
    * restrictions[i].length == 2
    * 0 <= xi, yi <= n - 1
    * xi != yi
    * 1 <= requests.length <= 1000
    * requests[j].length == 2
    * 0 <= uj, vj <= n - 1
    * uj != vj
    """

    def friend_requests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:
        parent = list(range(n))
        rank = [0] * n

        def find(x: int) -> int:
            # Path compression for faster subsequent lookups.
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x: int, y: int) -> None:
            # Union by rank to keep trees balanced.
            rx, ry = find(x), find(y)
            if rx == ry:
                return
            if rank[rx] < rank[ry]:
                parent[rx] = ry
            elif rank[rx] > rank[ry]:
                parent[ry] = rx
            else:
                parent[ry] = rx
                rank[rx] += 1

        result: list[bool] = []
        for u, v in requests:
            pu, pv = find(u), find(v)
            if pu == pv:
                # Already in the same component.
                result.append(True)
                continue

            # Check whether merging the two components violates any restriction.
            can_merge = True
            for x, y in restrictions:
                px, py = find(x), find(y)
                if (pu == px and pv == py) or (pu == py and pv == px):
                    can_merge = False
                    break

            if can_merge:
                union(u, v)
                result.append(True)
            else:
                result.append(False)

        return result

    friendRequests = friend_requests
