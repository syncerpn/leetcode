# wasting an hour thinking about a dp solution
# meanwhile can be solved simply by greedy
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if len(hamsters) == 1:
            return -1 if hamsters[0] == "H" else 0
        if "HHH" in hamsters or hamsters[:2] == "HH" or hamsters[-2:] == "HH":
            return -1
        ans = 0
        s = [i for i, c in enumerate(hamsters) if c == "H"]
        n = len(s)
        i = 0
        while i < n:
            if i < n - 1 and s[i+1] - s[i] == 2:
                i += 1
            ans += 1
            i += 1
        return ans