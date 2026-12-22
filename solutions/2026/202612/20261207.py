# https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/


class Solution:
    """2086. Minimum Number of Food Buckets to Feed the Hamsters

    You are given a 0-indexed string hamsters where hamsters[i] is either:

    * 'H' indicating that there is a hamster at index i, or

    * '.' indicating that index i is empty.

    You will add some number of food buckets at the empty indices in order to
    feed the hamsters. A hamster can be fed if there is at least one food
    bucket to its left or to its right. More formally, a hamster at index i
    can be fed if you place a food bucket at index i - 1 and/or at index i + 1.

    Return the minimum number of food buckets you should place at empty indices
    to feed all the hamsters or -1 if it is impossible to feed all of them.

    Constraints:

    * 1 <= hamsters.length <= 10**5

    * hamsters[i] is either 'H' or '.'.
    """

    def minimum_buckets(self, hamsters: str) -> int:
        # Convert to list so we can mark bucket placements in place.
        street = list(hamsters)
        n = len(street)
        count = 0
        for i in range(n):
            if street[i] != "H":
                continue
            # Already fed by a bucket placed on the left.
            if i > 0 and street[i - 1] == "B":
                continue
            # Prefer placing a bucket on the right so it can also feed a later hamster.
            if i + 1 < n and street[i + 1] == ".":
                street[i + 1] = "B"
                count += 1
            # Otherwise try the left side.
            elif i > 0 and street[i - 1] == ".":
                street[i - 1] = "B"
                count += 1
            else:
                return -1
        return count

    minimumBuckets = minimum_buckets
