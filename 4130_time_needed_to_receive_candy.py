# easy
class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        if 2 * numAdults >= numChildren + 1:
            return -5 + 5 * ((numChildren + 1) // 8 + int((numChildren + 1) % 8 > 0))
        r = numAdults % 4
        t = numAdults // 4
        numChildren = numChildren + 1 - t * 8
        if r > 0:
            t += 1
            numChildren -= (12 - r)
        return -5 + 5 * (numChildren // 12 + int(numChildren % 12 != 0) + t)