# easy
class Solution:
    def minRange(self, a: int, b: int, c: int) -> int:
        a, b, c = sorted([a, b, c])
        return min(c - a, b)