class Solution:
    def firstUniqChar(self, s: str) -> int:
        freq={}
        for i in s:
            freq[i]=freq.get(i,0)+1
        i=0
        while i<len(s):
            if freq[s[i]]==1:
                return i
            i+=1
        return -1
