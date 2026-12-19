class Solution(object):
    def lastStoneWeight(self, stones):
        stones = [ -i  for i in stones  ]
        heapq.heapify(stones) 

        while len(stones)>1 :  
            x = -heapq.heappop(stones)
            y = -heapq.heappop(stones) 
            rem =  x-y
            if rem:
                heapq.heappush(stones, -rem)
        return -stones[0] if stones else 0
