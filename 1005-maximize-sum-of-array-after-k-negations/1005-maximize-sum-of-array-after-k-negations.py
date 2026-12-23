class Solution(object):
    def largestSumAfterKNegations(self, nums, k):
        nums.sort()
        i = 0
        while i<len(nums) and  nums[i] < 0 and k  :
                nums[i] = -nums[i] 
                k-=1  
                i+=1 
        if k%2 == 1:
            nums.sort()
            nums[0] = -nums[0]
        return sum(nums)
        
