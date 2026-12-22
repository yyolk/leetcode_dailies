# https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/


class Solution:
    """3545. Minimum Deletions for At Most K Distinct Characters

    You are given a string `s` consisting of lowercase English letters, and an
    integer `k`.

    Your task is to delete some (possibly none) of the characters in the string
    so that the number of **distinct** characters in the resulting string is
    **at most** `k`.

    Return the **minimum** number of deletions required to achieve this.

    Constraints:

    * `1 <= s.length <= 16`

    * `1 <= k <= 16`

    * `s` consists only of lowercase English letters.
    """

    def min_deletion(self, s: str, k: int) -> int:
        # Count frequency of each character.
        freq: list[int] = [0] * 26
        for char in s:
            freq[ord(char) - ord("a")] += 1

        # Collect only positive frequencies and sort ascending so rarest come first.
        counts = sorted(f for f in freq if f > 0)
        distinct = len(counts)

        # Already at most k distinct characters: nothing to delete.
        if distinct <= k:
            return 0

        # Must eliminate the (distinct - k) rarest characters entirely.
        # Sum their frequencies to get the minimum deletions.
        return sum(counts[: distinct - k])

    minDeletion = min_deletion
