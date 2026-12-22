class Solution(object):
    def tribonacci(self, n):
        if  n<=1 :
            return n
        
        dp = [-1]* (n+1)
        dp[0] = 0
        dp[1] = 1 
        dp[2] = 1
        for i in range(3,n+1):
            dp[i]  = dp[i-1] + dp[i-2] + dp[i-3] 
        return dp[-1]





        # memo = [-1] * (n+1)
        # def helper(n):
        #     if n == 0:
        #         return 0
        #     if n<=2:
        #         return 1 
        #     if memo[n]!= -1:
        #         return memo[n] 
        #     memo[n] =  helper(n-1)+helper(n-2)+helper(n-3)
            
        #     return memo[n]
        # return helper(n)
