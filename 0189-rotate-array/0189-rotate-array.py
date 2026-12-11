class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        count=0
        for i in range(len(nums)-1,-1,-1):
            if count==k:
                return nums
            s=nums.pop()
            nums.insert(0,s)
            count+=1
        return nums
