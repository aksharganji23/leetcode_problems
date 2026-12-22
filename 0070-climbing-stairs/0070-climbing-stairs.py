class Solution(object):
    def climbStairs(self, n):
        memo = [-1] * (n+1)

        def helper(n):
            if n<=1:
                return 1 
            if memo[n]!=-1:
                return memo[n]
            memo[n] =  helper(n-1) + helper(n-2)
            return memo[n]
        return helper(n)
        
