class Solution(object):
    def climbStairs(self, n):

        # memoization
        # memo = [-1] * (n+1)
        # memo[0] = 1
        # memo[1] = 1
        # def helper(n):
        #     if memo[n]!=-1:
        #         return memo[n]
        #     memo[n] =  helper(n-1) + helper(n-2)
        #     return memo[n]
        # return helper(n)


        dp = [-1]*(n+1)
        dp[0] = 1 
        dp[1] = 1 
        for i in range(2,n+1):
            dp[i] = dp[i-1] + dp[i-2] 
        return dp[-1]
        
