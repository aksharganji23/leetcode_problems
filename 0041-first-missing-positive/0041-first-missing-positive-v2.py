class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        nums.sort()
        target=1
        for i in nums:
            if i==target and i>0:
                target+=1
            elif i>target:
                return target
        return target
