# easy
class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        for _ in range(k):
            ans = []
            for i in range(n):
                d = 0
                if i > 0 and nums[i] > nums[i-1]:
                    d += 1
                if i < n - 1 and nums[i] <= nums[i+1]:
                    d -= 1
                ans.append(nums[i] + d)
            nums = ans[:]
        return ans