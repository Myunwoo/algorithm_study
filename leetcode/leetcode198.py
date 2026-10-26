class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        elif len(nums) == 2:
            return max(nums)
        elif len(nums) == 3:
            return max(nums[-3] + nums[-1], nums[-2])
        
        dp = [n for n in nums]
        dp[2] += dp[0]
        for i in range(3, len(nums)):
            dp[i] = max(dp[i] + dp[i-2], dp[i] + dp[i-3])
        
        print(dp)
        
        return max(dp[-2], dp[-1])



class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        dp = [0] * len(nums)
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])

        for i in range(2, len(nums)):
            dp[i] = max(
                dp[i - 1],          # 현재 집을 안 털기
                dp[i - 2] + nums[i] # 현재 집을 털기
            )

        return dp[-1]