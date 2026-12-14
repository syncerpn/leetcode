# easy
class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        def rev(a):
            b = 0
            while a > 0:
                c = a % 10
                b = b * 10 + c
                a //= 10
            return b
        s = set(nums)
        for a in s:
            if rev(a) not in s:
                return a
        return -1