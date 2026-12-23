class Solution(object):
    def jump(self, nums):
        d = len(nums) - 1 
        step = 0
        while d:
            for p in range(d-1,-1,-1):
                if p + nums[p] >= d:
                    c = p 
            d = c 
            step += 1
        return step
        
