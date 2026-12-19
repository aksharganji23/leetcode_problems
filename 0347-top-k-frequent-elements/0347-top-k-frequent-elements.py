class Solution(object):
    def topKFrequent(self, nums, k):
        hash_map = Counter(nums)
        heap = []
        for key , v in hash_map.items():
            heapq.heappush(heap,(-v , key))
        res = []
        for i in range(k):
            v , key = heapq.heappop(heap)
            res.append(key)
        return res
        
