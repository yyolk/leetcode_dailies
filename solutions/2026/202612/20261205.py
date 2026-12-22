# https://leetcode.com/problems/resulting-string-after-adjacent-removals/


class Solution:
    """3561. Resulting String After Adjacent Removals

    You are given a string `s` consisting of lowercase English letters.

    You **must** repeatedly perform the following operation while the
    string `s` has at least two **consecutive** characters:

    * Remove the **leftmost** pair of **adjacent** characters in the
      string that are **consecutive** in the alphabet, in either order
      (e.g., `'a'` and `'b'`, or `'b'` and `'a'`).

    * Shift the remaining characters to the left to fill the gap.

    Return the resulting string after no more operations can be
    performed.

    **Note:** Consider the alphabet as circular, thus `'a'` and `'z'`
    are consecutive.

    Constraints:

    * `1 <= s.length <= 10^5`

    * `s` consists only of lowercase English letters.
    """

    def resulting_string(self, s: str) -> str:
        # Use a stack to remove adjacent consecutive letters on the fly.
        # Alphabet is circular, so |ord(a)-ord(b)| is 1 or 25.
        stack: list[str] = []
        for c in s:
            if stack and abs(ord(c) - ord(stack[-1])) in (1, 25):
                stack.pop()
            else:
                stack.append(c)
        return "".join(stack)

    resultingString = resulting_string
