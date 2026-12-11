class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        n_s=set(nums)
        if max(nums)<=0:    return 1
        for i in range(1,max(nums)+1):
            if i not in n_s:
                return i
        return max(nums)+1
