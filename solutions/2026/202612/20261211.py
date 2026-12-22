# https://leetcode.com/problems/subsequence-after-one-replacement/


class Solution:
    """3983. Subsequence After One Replacement

    You are given two strings `s` and `t` consisting of lowercase English
    letters.

    You may choose **at most** one index in `s` and replace the character at
    that index with any lowercase English letter.

    Return `true` if it is possible to make `s` a subsequence of `t`;
    otherwise, return `false`.

    Constraints:

    * `1 <= s.length, t.length <= 10**5`

    * `s` and `t` consist only of lowercase English letters.
    """

    def can_make_subsequence(self, s: str, t: str) -> bool:
        # Early exit: s cannot be a subsequence if longer than t.
        if len(s) > len(t):
            return False

        m = len(s)
        # i0: matched length without using the replacement.
        # i1: matched length using at most one replacement.
        i0 = i1 = 0
        # Scan t once, advancing both match lengths.
        for ch in t:
            if i1 == m:
                break
            # Exact match for the one-replacement pointer.
            if i1 < m and s[i1] == ch:
                i1 += 1
            # Reserve the single replacement just after the no-replacement match.
            i1 = max(i1, i0 + 1)
            # Exact match for the no-replacement pointer.
            if i0 < m and s[i0] == ch:
                i0 += 1

        return i1 == m

    canMakeSubsequence = can_make_subsequence
