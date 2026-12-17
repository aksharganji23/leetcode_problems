class Solution(object):
    def nextGreaterElements(self, nums):
        
        stack = []
        res = [-1] * len(nums)
        for index in range(len(nums)*2):
            i = index % len(nums)
            while stack and nums[i]> nums[stack[-1]]:
                res[ stack.pop() ]  = nums[i]
            if index<len(nums): stack.append(i) 
        return res
        
