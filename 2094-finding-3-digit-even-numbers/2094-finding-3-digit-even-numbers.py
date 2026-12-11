class Solution:
    def findEvenNumbers(self, digits: list[int]) -> list[int]:
        s=0
        ans=set()
        for i in range(len(digits)):
            for j in range(len(digits)):
                for k in range(len(digits)):
                    if i==j or j==k or k==i:
                        continue
                    elif digits[i]!=0 and digits[k]%2==0:
                        s=(digits[i])*100+(digits[j])*10+(digits[k])
                        ans.add(s)
                        s=0                 
        return sorted(ans)
