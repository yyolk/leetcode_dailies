# https://leetcode.com/problems/match-substring-after-replacement/


class Solution:
    """2301. Match Substring After Replacement

    You are given two strings `s` and `sub`. You are also given a 2D character array
    `mappings` where `mappings[i] = [oldi, newi]` indicates that you may perform the
    following operation **any** number of times:

    * **Replace** a character `oldi` of `sub` with `newi`.

    Each character in `sub` **cannot** be replaced more than once.

    Return `true` *if it is possible to make* `sub` *a substring of* `s` *by replacing
    zero or more characters according to* `mappings`. Otherwise, return `false`.

    A **substring** is a contiguous non-empty sequence of characters within a string.

    Constraints:

    * `1 <= sub.length <= s.length <= 5000`

    * `0 <= mappings.length <= 1000`

    * `mappings[i].length == 2`

    * `oldi != newi`

    * `s` and `sub` consist of uppercase and lowercase English letters and digits.

    * `oldi` and `newi` are either uppercase or lowercase English letters or digits."""

    def match_replacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        # Map each old character to the set of characters it may become.
        allowed: dict[str, set[str]] = {}
        for old, new in mappings:
            allowed.setdefault(old, set()).add(new)

        n, m = len(s), len(sub)
        # Slide a window of length m over s.
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                # Window char must equal the sub char or be a valid replacement.
                if s[i + j] != sub[j] and s[i + j] not in allowed.get(sub[j], set()):
                    match = False
                    break
            if match:
                return True
        return False

    matchReplacement = match_replacement
