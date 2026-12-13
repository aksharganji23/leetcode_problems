class Solution:
    def repeatedNTimes(self, nums: list[int]) -> int:
        a=set()
        for i in nums:
            if i in a:
                return i
            a.add(i)
