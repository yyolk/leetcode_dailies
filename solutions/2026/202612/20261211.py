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
        n, m = len(s), len(t)
        if n > m:
            return False

        # prefix[i] = earliest index in t that matches s[i] after matching
        # the prefix s[0..i-1]. -1 means the prefix cannot be matched.
        prefix = [-1] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            prefix[i] = j
            j += 1

        # Already a subsequence with no replacement needed.
        if prefix[n - 1] != -1:
            return True

        # suffix[i] = latest index in t that matches s[i] before matching
        # the suffix s[i+1..n-1]. -1 means the suffix cannot be matched.
        suffix = [-1] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suffix[i] = j
            j -= 1

        # Try replacing exactly the character at each index i.
        # The prefix before i and the suffix after i must both be matchable,
        # and there must be at least one free slot in t between them for the
        # replaced character.
        for i in range(n):
            left = prefix[i - 1] if i > 0 else -1
            right = suffix[i + 1] if i < n - 1 else m

            if (i == 0 or prefix[i - 1] != -1) and (i == n - 1 or suffix[i + 1] != -1):
                if right - left >= 2:
                    return True

        return False

    canMakeSubsequence = can_make_subsequence
