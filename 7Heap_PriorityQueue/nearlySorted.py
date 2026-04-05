import heapq

def nearlySorted(arr, k):
    n  = len(arr)
    minHeap = [] # increasing order , sorted 
    for i in range(k+1):
        heapq.heappush(minHeap, arr[i])
    
    idx = 0
    for i in range(k + 1, n):
        arr[idx] = heapq.heappop(minHeap)
        idx += 1
        heapq.heappush(minHeap, arr[i])
    
    while len(minHeap) > 0:
        arr[idx] = heapq.heappop(minHeap)
        idx += 1
    return arr
print(nearlySorted([3, 2, 1, 5, 6, 4], 2))