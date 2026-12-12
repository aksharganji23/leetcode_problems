class Solution:
    def maxKDistinct(self, nums: List[int], k: int) -> List[int]:
        nums.sort(reverse=True)
        res=[]
        for i in range(len(nums)):
            if nums[i] not in res:
                res.append(nums[i])
            if len(res)==k:
                break
        return res
