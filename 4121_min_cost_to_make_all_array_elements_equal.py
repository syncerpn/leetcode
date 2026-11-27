# shitty implementation
# this is tje nicest one
class Solution:
    def minCost(self, nums: list[int]) -> int:
        n = len(nums)
        ans = inf
        l = 0
        s = []
        for r in range(n):
            if nums[r] != nums[l]:
                s.append((l, r))
                l = r
        s.append((l, r+1))
        for l, r in s:
            if (l == 0 and r == 1) or (l == n - 1 and r == n):
                continue
            ans = min(ans, nums[l] * (n - r + l))
        return ans