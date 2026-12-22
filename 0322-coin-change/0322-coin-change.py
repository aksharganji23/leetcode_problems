class Solution(object):
    def coinChange(self, coins, amount):
        dp = [float('inf')]*(amount+1)
        dp[0] = 0

        for amt in range(1 , amount+1):
            for c in coins:
                if amt - c >=0:
                    dp[amt]  =  min(dp[amt] , dp[amt-c] +1)
        return     dp[-1]  if dp[-1] != float('inf') else -1

















        # memo = [float('inf')] * (amount+1)
        # def h(amt):
        #     if amt == 0:
        #         return 0
            
        #     if memo[amt] != float('inf'):
        #         return memo[amt]
                
        #     for c in coins:
        #         if amt - c >=0:
        #            memo[amt] = min(memo[amt], h(amt - c) +1) 
        #     return memo[amt]

        # res = h(amount) 
        # return  res if res != float('inf') else -1 
