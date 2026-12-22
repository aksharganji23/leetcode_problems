class Solution(object):
    def climbStairs(self, n):
        memo = [-1] * (n+1)
        memo[0] = 1
        memo[1] = 1
        def helper(n):
            if memo[n]!=-1:
                return memo[n]
            memo[n] =  helper(n-1) + helper(n-2)
            return memo[n]
        return helper(n)
        
