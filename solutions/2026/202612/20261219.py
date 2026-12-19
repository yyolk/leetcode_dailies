# https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/


class Solution:
    """1961. Check If String Is a Prefix of Array

    Given a string `s` and an array of strings `words`, determine whether `s` is a
    **prefix string** of `words`.

    A string `s` is a **prefix string** of `words` if `s` can be made by concatenating
    the first `k` strings in `words` for some **positive** `k` no larger than
    `words.length`.

    Return `true` *if* `s` *is a **prefix string** of* `words`*, or* `false`
    *otherwise*.

    Constraints:

    * `1 <= words.length <= 100`

    * `1 <= words[i].length <= 20`

    * `1 <= s.length <= 1000`

    * `words[i]` and `s` consist of only lowercase English letters.
    """

    def is_prefix_string(self, s: str, words: list[str]) -> bool:
        # Track current position in s while matching successive words.
        pos = 0
        for word in words:
            # Already covered s exactly; extra word makes the concat longer.
            if pos == len(s):
                return False
            # Next segment of s must match this word exactly.
            if not s.startswith(word, pos):
                return False
            pos += len(word)
            # Exact cover of s by this prefix of words.
            if pos == len(s):
                return True
        # Words exhausted without covering s exactly.
        return False

    isPrefixString = is_prefix_string
