# lee's solution
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        i = j = 0
        for c in t:
            j = max(j + (j < n and c == s[j]), i + 1)
            i += i < n and c == s[i]
        return j >= n

# expanded version, dp
# dp0: max match len without replacement
# dp1: max match len with replacement
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        if n > len(t):
            return False
        dp0, dp1 = 0, 0
        for c in t:
            dp0n, dp1n = dp0, dp1
            if dp0 < n and s[dp0] == c:
                dp0n = dp0 + 1
            dp1n = max(dp0 + 1, dp1 + int(dp1 < n and c == s[dp1]))
            dp0, dp1 = dp0n, dp1n
        return dp1 >= n