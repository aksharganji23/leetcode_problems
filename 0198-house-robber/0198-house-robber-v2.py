class Solution(object):
    def rob(self, nums):
        dp  =  [0,0] + nums 
        n = len(dp)
        for i in range(2,n):
            dp[i] = max(dp[i] + dp[i-2] , dp[i-1]) 
        return dp[-1]





        # n = len(nums)
        # memo = [-1]* n
        # def h(i):
        #     if i >= len(nums):
        #         return 0
        #     if memo[i] != -1:
        #         return memo[i]

        #     memo[i] =  max(nums[i]+h(i+2) , h(i+1)) 
            
        #     return memo[i]

        # return h(0)
        
