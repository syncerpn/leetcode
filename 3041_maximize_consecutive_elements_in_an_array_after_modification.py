# actually pretty easy for a 2200-rating question
class Solution:
    def maxSelectedElements(self, nums: List[int]) -> int:
        nums.sort()
        dp = [0] * (max(nums) + 2)
        for a in nums:
            dp[a], dp[a+1] = dp[a-1] + 1, dp[a] + 1
        return max(dp)

# safer mem for higher constraints
class Solution:
    def maxSelectedElements(self, nums: List[int]) -> int:
        nums.sort()
        dp = defaultdict(int)
        for a in nums:
            dp[a], dp[a+1] = dp[a-1] + 1, dp[a] + 1
        return max(dp.values())