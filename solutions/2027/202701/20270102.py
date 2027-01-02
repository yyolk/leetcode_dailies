# https://leetcode.com/problems/second-largest-digit-in-a-string/


class Solution:
    """1796. Second Largest Digit in a String

    Given an alphanumeric string `s`, return *the **second largest** numerical digit
    that appears in* `s`*, or* `-1` *if it does not exist*.

    An **alphanumeric** string is a string consisting of lowercase English letters and
    digits.

    Constraints:

    * `1 <= s.length <= 500`

    * `s` consists of only lowercase English letters and digits.
    """

    def second_highest(self, s: str) -> int:
        # Track the largest and second-largest distinct digits seen.
        # Initialize to -1 so any real digit (0-9) is larger.
        largest = -1
        second = -1
        for char in s:
            if char.isdigit():
                digit = int(char)
                if digit > largest:
                    # New largest; old largest becomes second.
                    second = largest
                    largest = digit
                elif largest > digit > second:
                    # Strictly between largest and current second.
                    second = digit
        return second

    secondHighest = second_highest
