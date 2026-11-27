# easy
class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return 1
        ans = (1 if nums[0] >= nums[1] else 0) + (1 if nums[-1] >= nums[-2] else 0)
        for i in range(1, n-1):
            if 2 * nums[i] >= nums[i-1] + nums[i+1]:
                ans += 1
        return ans