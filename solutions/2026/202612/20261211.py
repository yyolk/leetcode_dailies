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

        i = 0
        used_replacement = False
        # Greedily advance through s, matching exactly or using the single free
        # replacement when a mismatch occurs.
        for ch in t:
            if i == len(s):
                break
            if s[i] == ch:
                i += 1
            elif not used_replacement:
                # Use the one allowed replacement to accept any character.
                used_replacement = True
                i += 1

        return i == len(s)

    canMakeSubsequence = can_make_subsequence
