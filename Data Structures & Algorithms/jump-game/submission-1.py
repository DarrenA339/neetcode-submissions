class Solution:
    def canJump(self, nums: List[int]) -> bool:
        dp = [0] * (len(nums))
        dp[0] = 1
        for i in range(len(nums)):
            if dp[i] == 0:
                return False
            if dp[-1] == 1:
                return True
            for j in range(i, min(i + nums[i] + 1, len(nums))):
                dp[j] = 1