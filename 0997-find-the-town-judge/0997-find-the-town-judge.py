class Solution(object):
    def findJudge(self, n, trust):
        
        temp = [0]*(n+1)
        for g,t in trust:
            temp[g] -= 1 
            temp[t] += 1 
        for i in range(1,n+1):
            if temp[i] == n-1 :
                return i 
        return -1
