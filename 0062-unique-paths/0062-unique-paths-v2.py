class Solution(object):
    def uniquePaths(self, m, n): 
       
        grid = [1]*n 

        for i in range(1,m):
            for j in range(1,n):
                grid[j] = grid[j] + grid[j-1]
        return grid[-1]
        
