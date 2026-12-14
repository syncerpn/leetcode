# incl-excl theorem + binary search
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = math.lcm(a, b)
        ac = math.lcm(a, c)
        bc = math.lcm(b, c)
        abc = math.lcm(a, bc)
        def count(x):
            return x // a + x // b + x // c - x // ab - x // ac - x // bc + x // abc
        
        l, r = 1, 2_000_000_000
        while l < r:
            m = (l + r) // 2
            if count(m) >= n:
                r = m
            else:
                l = m + 1
        return l