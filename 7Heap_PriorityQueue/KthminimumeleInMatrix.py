

import heapq
def KtheleinMatrix(arr, k):
    n = len(arr)
    m =  len(arr[0])
    minHeap = []
    for i in range(n):
        if len(arr[i]) > 0:
            heapq.heappush(minHeap, (arr[i][0], i ,0))
            
    output = []
    
    while len(minHeap) > 0:
        val, row, col =  heapq.heappop(minHeap)
        output.append(val)
        if len(output) == k:
            return output[k-1]
        if col + 1 < len(arr[row]):
            heapq.heappush(minHeap, (arr[row][col+1], row, col+1))
    
print(KtheleinMatrix([[10, 20, 30, 40],    
                    [15, 25, 35, 45],
                    [24, 29, 37, 48],
                    [32, 33, 39, 50]],3))
