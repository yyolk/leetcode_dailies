# https://leetcode.com/problems/replace-all-digits-with-characters/


class Solution:
    """1844. Replace All Digits with Characters

    You are given a 0-indexed string s that has lowercase English letters in its
    even indices and digits in its odd indices.

    You must perform an operation shift(c, x), where c is a character and x is a
    digit, that returns the xth character after c.

    For example, shift('a', 5) = 'f' and shift('x', 0) = 'x'.

    For every odd index i, you want to replace the digit s[i] with the result of
    the shift(s[i-1], s[i]) operation.

    Return s after replacing all digits. It is guaranteed that
    shift(s[i-1], s[i]) will never exceed 'z'.

    Note that shift(c, x) is not a preloaded function, but an operation to be
    implemented as part of the solution.

    Constraints:

    * 1 <= s.length <= 100
    * s consists only of lowercase English letters and digits.
    * shift(s[i-1], s[i]) <= 'z' for all odd indices i.
    """

    def replace_digits(self, s: str) -> str:
        # Convert to a mutable list of characters for in-place updates.
        chars = list(s)
        # Process only odd indices where digits sit.
        for i in range(1, len(chars), 2):
            # Shift the preceding letter by the numeric value of the digit.
            chars[i] = chr(ord(chars[i - 1]) + int(chars[i]))
        return "".join(chars)

    replaceDigits = replace_digits
