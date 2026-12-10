class Solution:
    def reverseVowels(self, s: str) -> str:
        i,j=0,len(s)-1
        s=list(s)
        vowels={'a','e','i','o','u','A','E','I','O','U'}
        while i<j:
            if s[i] in vowels and s[j] in vowels:
                s[i],s[j]=s[j],s[i]
                i+=1
                j-=1
            elif s[i] not in vowels:
                i+=1
            elif s[j] not in vowels:
                j-=1
        return "".join(s)
