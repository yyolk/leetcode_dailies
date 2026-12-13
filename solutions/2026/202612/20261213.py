# https://leetcode.com/problems/replace-all-digits-with-characters/


class Solution:
    """1844. Replace All Digits with Characters

    You are given a **0-indexed** string `s` that has lowercase English letters in its
    **even** indices and digits in its **odd** indices.

    You must perform an operation `shift(c, x)`, where `c` is a character and `x` is a
    digit, that returns the `xth` character after `c`.

    * For example, `shift('a', 5) = 'f'` and `shift('x', 0) = 'x'`.

    For every **odd** index `i`, you want to replace the digit `s[i]` with the result of
    the `shift(s[i-1], s[i])` operation.

    Return `s`after replacing all digits. It is **guaranteed** that`shift(s[i-1],
    s[i])`will never exceed`'z'`.

    **Note** that `shift(c, x)` is **not** a preloaded function, but an operation *to be
    implemented* as part of the solution.

    Constraints:

    * `1 <= s.length <= 100`

    * `s` consists only of lowercase English letters and digits.

    * `shift(s[i-1], s[i]) <= 'z'` for all **odd** indices `i`."""

    def replace_digits(self, s: str) -> str:
        """...

        Proposed solution ...

        Args:
            s (str): ...

        Returns:
            str: ..."""
        ...

    replaceDigits = replace_digits
