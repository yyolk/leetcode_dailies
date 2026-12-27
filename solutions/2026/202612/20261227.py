# https://leetcode.com/problems/traffic-signal-color/


class Solution:
    """3894. Traffic Signal Color

    You are given an integer timer representing the remaining time (in
    seconds) on a traffic signal.

    The signal follows these rules:

    * If timer == 0, the signal is "Green"
    * If timer == 30, the signal is "Orange"
    * If 30 < timer <= 90, the signal is "Red"

    Return the current state of the signal. If none of the above
    conditions are met, return "Invalid".

    Constraints:

    * 0 <= timer <= 1000
    """

    def traffic_signal(self, timer: int) -> str:
        # Exact match for green.
        if timer == 0:
            return "Green"
        # Exact match for orange.
        if timer == 30:
            return "Orange"
        # Range check for red.
        if 30 < timer <= 90:
            return "Red"
        # All other values are invalid.
        return "Invalid"

    trafficSignal = traffic_signal
