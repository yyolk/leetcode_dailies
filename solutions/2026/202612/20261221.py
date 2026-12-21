# https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/

from functools import lru_cache


class Solution:
    """2060. Check if an Original String Exists Given Two Encoded Strings

    An original string, consisting of lowercase English letters, can be
    encoded by the following steps:

    * Arbitrarily **split** it into a **sequence** of some number of
      **non-empty** substrings.

    * Arbitrarily choose some elements (possibly none) of the sequence,
      and **replace** each with **its length** (as a numeric string).

    * **Concatenate** the sequence as the encoded string.

    For example, **one way** to encode an original string "abcdefghijklmnop"
    might be:

    * Split it as a sequence: ["ab", "cdefghijklmn", "o", "p"].

    * Choose the second and third elements to be replaced by their
      lengths, respectively. The sequence becomes ["ab", "12", "1", "p"].

    * Concatenate the elements of the sequence to get the encoded string:
      "ab121p".

    Given two encoded strings `s1` and `s2`, consisting of lowercase English
    letters and digits `1-9` (inclusive), return `true` *if there exists an
    original string that could be encoded as **both*** `s1` *and* `s2`*.
    Otherwise, return* `false`.

    **Note**: The test cases are generated such that the number of
    consecutive digits in `s1` and `s2` does not exceed `3`.

    Constraints:

    * `1 <= s1.length, s2.length <= 40`

    * `s1` and `s2` consist of digits `1-9` (inclusive), and lowercase
      English letters only.

    * The number of consecutive digits in `s1` and `s2` does not exceed
      `3`.
    """

    def possibly_equals(self, s1: str, s2: str) -> bool:
        """Check existence of a common original string for the two encodings.

        Uses DFS with memoization tracking indices and length difference.
        """

        @lru_cache(maxsize=None)
        def dfs(i: int, j: int, diff: int) -> bool:
            # Both fully consumed only if lengths match.
            if i == len(s1) and j == len(s2):
                return diff == 0

            # Consume a 1-3 digit number from s1, adding its value to diff.
            if i < len(s1) and s1[i].isdigit():
                num = 0
                for k in range(i, min(i + 3, len(s1))):
                    if not s1[k].isdigit():
                        break
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        return True

            # Consume a 1-3 digit number from s2, subtracting from diff.
            if j < len(s2) and s2[j].isdigit():
                num = 0
                for k in range(j, min(j + 3, len(s2))):
                    if not s2[k].isdigit():
                        break
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - num):
                        return True

            # Match or skip letters according to the current difference.
            if diff == 0:
                # Equal letters when no pending length difference.
                if (
                    i < len(s1)
                    and j < len(s2)
                    and not s1[i].isdigit()
                    and not s2[j].isdigit()
                    and s1[i] == s2[j]
                ):
                    return dfs(i + 1, j + 1, 0)
            elif diff > 0:
                # s1 ahead: skip a letter on s2 to reduce the lead.
                if j < len(s2) and not s2[j].isdigit():
                    return dfs(i, j + 1, diff - 1)
            else:
                # s2 ahead: skip a letter on s1 to increase diff.
                if i < len(s1) and not s1[i].isdigit():
                    return dfs(i + 1, j, diff + 1)

            return False

        return dfs(0, 0, 0)

    possiblyEquals = possibly_equals
