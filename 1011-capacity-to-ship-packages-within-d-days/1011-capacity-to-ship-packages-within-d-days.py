class Solution(object):
    def shipWithinDays(self, weights, days):
        
        def is_possible(mc):
            c = 0
            day = 1 
            for w in weights: 
                c+= w 
                if c > mc:
                    day += 1 
                    c = w
                    if day > days:
                        return False 
            return True

        l = max(weights) 
        r = sum(weights) 

        ans = sum(weights) 
        while l<=r:
            m = (l+r) //2 
            if is_possible(m):
                ans = m 
                r = m - 1 
            else:
                l = m + 1 
        return ans




