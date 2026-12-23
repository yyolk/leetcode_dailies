# https://leetcode.com/problems/total-appeal-of-a-string/


class Solution:
    """2262. Total Appeal of A String

    The appeal of a string is the number of distinct characters found in the
    string.

    For example, the appeal of "abbca" is 3 because it has 3 distinct
    characters: 'a', 'b', and 'c'.

    Given a string s, return the total appeal of all of its substrings.

    A substring is a contiguous sequence of characters within a string.

    Constraints:

    * 1 <= s.length <= 10^5

    * s consists of lowercase English letters.
    """

    def appeal_sum(self, s: str) -> int:
        # Track the most recent index of each lowercase letter (-1 if unseen).
        last = [-1] * 26
        n = len(s)
        total = 0
        for i, char in enumerate(s):
            idx = ord(char) - ord("a")
            # This occurrence is new for every substring that starts after the
            # previous occurrence of the same character and ends at or after i.
            total += (i - last[idx]) * (n - i)
            last[idx] = i
        return total

    appealSum = appeal_sum
