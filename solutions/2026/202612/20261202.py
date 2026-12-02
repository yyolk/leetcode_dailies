# https://leetcode.com/problems/smallest-string-with-swaps/


class Solution:
    """1202. Smallest String With Swaps

    You are given a string `s`, and an array of pairs of indices in the
    string `pairs` where `pairs[i] = [a, b]` indicates 2 indices
    (0-indexed) of the string.

    You can swap the characters at any pair of indices in the given
    `pairs` **any number of times**.

    Return the lexicographically smallest string that `s` can be changed
    to after using the swaps.

    Constraints:

    * `1 <= s.length <= 10^5`

    * `0 <= pairs.length <= 10^5`

    * `0 <= pairs[i][0], pairs[i][1] < s.length`

    * `s` only contains lower case English letters.
    """

    def smallest_string_with_swaps(
        self, s: str, pairs: list[list[int]]
    ) -> str:
        """Return the lex-smallest string obtainable by swapping pairs."""
        n = len(s)
        # Union-Find with path compression and union by rank.
        parent = list(range(n))
        rank = [0] * n

        def find(x: int) -> int:
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x: int, y: int) -> None:
            px, py = find(x), find(y)
            if px == py:
                return
            if rank[px] < rank[py]:
                px, py = py, px
            parent[py] = px
            if rank[px] == rank[py]:
                rank[px] += 1

        for a, b in pairs:
            union(a, b)

        # Group indices by component root.
        components: dict[int, list[int]] = {}
        for i in range(n):
            root = find(i)
            components.setdefault(root, []).append(i)

        result = list(s)
        # Within each component, place sorted characters on sorted indices.
        for indices in components.values():
            indices.sort()
            chars = sorted(s[i] for i in indices)
            for idx, ch in zip(indices, chars):
                result[idx] = ch

        return "".join(result)

    smallestStringWithSwaps = smallest_string_with_swaps
