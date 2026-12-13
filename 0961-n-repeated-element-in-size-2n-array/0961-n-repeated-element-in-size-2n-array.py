class Solution:
    def repeatedNTimes(self, nums: list[int]) -> int:
        n=len(nums)//2
        d={}
        for i in range(len(nums)):
            d[nums[i]]=d.get(nums[i],0)+1
        for i,j in d.items():
            if j==n:
                return i
