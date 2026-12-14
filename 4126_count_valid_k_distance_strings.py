# easy probability problem
class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        MOD = 1_000_000_007
        ans = 1
        for i in range(n):
            if i < k:
                ans = (ans * 26) % MOD
            else:
                ans = (ans * 25) % MOD
        return ans