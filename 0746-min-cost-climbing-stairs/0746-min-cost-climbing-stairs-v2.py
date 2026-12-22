class Solution(object):
    def minCostClimbingStairs(self, cost):
        
        n = len(cost)
        cost += [0]
        
        dp = [-1] * (n+1)
        dp[0] = cost[0]
        dp[1] = cost[1]
        for i in range(2 , n+1):
            dp[i]  = min(dp[i-1] , dp[i-2]) + cost[i] 
        return dp[-1]

    #    n = len(cost)
    #    memo = [-1]*(n+1)
    #    cost += [0]
    #    def helper(n):
    #         if n<=1:
    #             return cost[n]
    #         if memo[n] != -1:
    #             return memo[n]
    #         memo[n] = min(helper(n-1),helper(n-2))+cost[n]
    #         return memo[n]
        

    #    return  helper(n)
