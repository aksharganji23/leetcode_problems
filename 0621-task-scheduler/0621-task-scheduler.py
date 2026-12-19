class Solution(object):
    def leastInterval(self, tasks, n):
        heap = []
        for val in Counter(tasks).values():
            heapq.heappush(heap , -val)
        queue = []
        t = 0
        while heap or queue:
            t+=1 

            if heap:
                c = heapq.heappop(heap) 
                c+=1 
                if c != 0: queue.append((c ,t+n ))
            if queue and  queue[0][1] == t:
                count , time = queue.pop(0)
                heapq.heappush(heap , count)
        return t


        
