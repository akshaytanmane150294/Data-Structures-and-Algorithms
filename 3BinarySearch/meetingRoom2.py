

import heapq
def meetingRoom(interval):
    n = len(interval)
    heap = []
    interval.sort(key=lambda x: x[0])
    heapq.heappush(heap, interval[0][1])
    
    for i in range(1, n):
        start, end = interval[i]
        if start >= heap[0]:
            heapq.heappop(heap)
        heapq.heappush(heap, end)
    return len(heap)
            
print(meetingRoom([[1,5],[9,11],[3,10],[6,7]]))







