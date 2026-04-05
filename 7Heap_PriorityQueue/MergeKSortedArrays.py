
import heapq
def mergerKsortedArray(arr):
    minheap = []
    output  = []
    k = len(arr)
    for i in range(k):
        heapq.heappush(minheap,(arr[i][0], i ,0))
    
    while len(minheap) > 0:
        val, row, col = heapq.heappop(minheap)
        output.append(val)
        
        if col + 1 < k:
            heapq.heappush(minheap, (arr[row][col+1], row, col+1))
    return output    
print(mergerKsortedArray([[1, 3, 5, 7],
        [2, 4, 6, 8],
        [0, 9, 10, 11]]))