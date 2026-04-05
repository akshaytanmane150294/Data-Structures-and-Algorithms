
import heapq
def smallestRangeCoveringElementList(arr):
    n = len(arr)
    minHeap = []
    
    ans = [0]*2
    minEle = 0
    maxEle = 0
    
    for i in range(n):
        if len(arr[i]) > 0: 
            heapq.heappush(minHeap, (arr[i][0], i, 0))
            maxEle = max(maxEle, arr[i][0])
    
    minEle = minHeap[0][0]
    
    ans[0] = minEle
    ans[1] = maxEle
    
    while len(minHeap) == n:  # minheap ki size == Number of row  fixed rahe minheap
        val, row, col = heapq.heappop(minHeap)
        
        if col + 1 < len(arr[row]):
            heapq.heappush(minHeap, (arr[row][col+1], row, col+1))
            
            maxEle = max(maxEle, arr[row][col+1])
            minEle = minHeap[0][0]
            
            if maxEle - minEle < ans[1] - ans[0]:
                ans[0] = minEle
                ans[1] = maxEle
                
    return ans
print(smallestRangeCoveringElementList([[4, 7, 9, 12, 15], 
                                        [0, 8, 10, 14, 20], 
                                        [6, 12, 16, 30, 50]]))