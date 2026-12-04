# https://leetcode.com/problems/first-matching-character-from-both-ends/


class Solution:
    """3884. First Matching Character From Both Ends

    You are given a string s of length n consisting of lowercase English
    letters.

    Return the smallest index i such that s[i] == s[n - i - 1].

    If no such index exists, return -1.

    Constraints:

    * 1 <= n == s.length <= 100

    * s consists of lowercase English letters.
    """

    def first_matching_index(self, s: str) -> int:
        n = len(s)
        # Iterate from both ends inward; return first matching index.
        for i in range(n):
            if s[i] == s[n - i - 1]:
                return i
        return -1

    firstMatchingIndex = first_matching_index
