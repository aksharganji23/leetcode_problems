class Solution(object):
    def eraseOverlapIntervals(self, intervals):
        intervals.sort()
     
        count = 0
        p = intervals[0][1] 
        for s , e in intervals[1:]:
                if s < p:
                    count+=1 
                    p = min(p , e)
                else: 
                    p = e
        return count
