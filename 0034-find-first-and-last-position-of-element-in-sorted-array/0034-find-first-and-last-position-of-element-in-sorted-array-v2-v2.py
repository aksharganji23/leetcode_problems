class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
       
       
       _f = -1
       _l = -1
       l1 , l2 = 0 , 0
       r1 , r2  = len(nums)-1 , len(nums) -1
       while l1<=r1  or  l2<= r2:  
            if l1<=r1:
                m1 = (l1+r1) // 2
                if nums[m1] == target:
                    _f = m1 
                    r1 = m1 - 1 
                elif nums[m1]< target:    l1 = m1 + 1 
                else:   r1 = m1 - 1  
            if l2<=r2:
                m2 = (l2+r2) // 2
                if nums[m2] == target:
                    _l = m2 
                    l2 = m2 + 1 
                elif nums[m2]< target:    l2 = m2 + 1 
                else:   r2 = m2 - 1 
       return [_f , _l]
