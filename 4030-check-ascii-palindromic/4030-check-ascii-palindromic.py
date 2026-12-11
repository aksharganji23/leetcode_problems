class Solution:
    def isPalindromic(self, s: str) -> bool:
        asc=""
        for i in s:  
            temp =bin(ord(i)) 
            asc+= temp[0]+temp[2:]
        if asc==asc[::-1]:
            return True
        else:
            return False
