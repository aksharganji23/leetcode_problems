class Solution(object):
    def reorganizeString(self, s):
        hash_map = Counter(s)

        heap = []
        for k , v in hash_map.items():
            heapq.heappush(heap ,(-v,k))
        prev = None
        res = ""
        while prev or heap:
            if  prev and not heap:
                return ""

            c , v = heapq.heappop(heap)
            res+=v
            c+=1

            if prev:
                heapq.heappush(heap,prev)
                prev = None
            
            if c: 
                prev = (c , v) 
        return res
        
