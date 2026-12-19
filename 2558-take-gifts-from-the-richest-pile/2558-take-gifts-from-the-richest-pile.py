class Solution(object):
    def pickGifts(self, gifts, k): 
        gifts = [-i for i in gifts]
        heapq.heapify(gifts)

        for i in range(k):
            temp = -heapq.heappop(gifts)
            heapq.heappush( gifts ,  -floor(sqrt(temp)) )
        gifts = [-i for i in gifts]
      
        return int(sum(gifts))

        
