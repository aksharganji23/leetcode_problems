class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        t=len(nums)
        i=0
        j=0
        count=0
        while i<t-1 and j<=t-1:
            if nums[i]==nums[j] and count<2:
                count+=1
                j+=1
            elif nums[i]==nums[j]:
                nums.remove(nums[j])
                t-=1
            elif nums[i]!=nums[j]:
                i=j
                count=0
        return j+1
