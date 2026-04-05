

import heapq
def smallestRange(arr):
    n = len(arr)
    minHeap = []
    ans = [0]*2
    minEle = float('inf')
    maxEle = float('-inf')
    for i in range(n):
        if arr[i]:
            heapq.heappush(minHeap,(arr[i][0],i,0))
        maxEle = max(maxEle,arr[i][0])
    minEle = minHeap[0][0]
    
    ans[0] = minEle
    ans[1] = maxEle
    
    while len(minHeap) == n:
        val,row,col = heapq.heappop(minHeap)
        if col + 1 < len(arr[row]):
            col += 1
            heapq.heappush(minHeap,(arr[row][col],row,col))
            maxEle = max(maxEle, arr[row][col])
            minEle = minHeap[0][0]

            if (maxEle - minEle < ans[1] - ans[0]):
                ans[0] = minEle
                ans[1] = maxEle
    return ans
print(smallestRange([[4,10,15,24,26],[0,9,12,20],[5,18,22,30]]))