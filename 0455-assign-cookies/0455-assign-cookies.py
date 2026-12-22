class Solution(object):
    def findContentChildren(self, g, s):
        g.sort()
        s.sort()
        c = 0
        i = 0 
        for j in range(len(s)):
            if i>= len(g): break 

            if s[j] >= g[i]:
                c+=1 
                i+=1  
        return c
            
        
