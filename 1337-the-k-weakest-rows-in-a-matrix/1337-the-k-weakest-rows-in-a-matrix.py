class Solution(object):
    def kWeakestRows(self, mat, k):
        heap = []
        for i in range(len(mat)):
            heapq.heappush(heap, (sum(mat[i]) , i))
        res = []
        for i in range(k):
            s , i =  heapq.heappop(heap)
            res.append(i) 
        return res
