
import heapq
def constructTargetArrayMultipleSum(arr):
    sum = 0
    maxHeap = []
    for i in range(len(arr)):
        heapq.heappush(maxHeap, -arr[i])
        sum += arr[i]
    
    maxEle = 0
    RamainSum = 0
    element = 0
    while -maxHeap[0] != 1:
        maxEle = -heapq.heappop(maxHeap)
        RamainSum = sum - maxEle
        
        if RamainSum <= 0 or RamainSum >= maxEle:
            return 0
        element = maxEle % RamainSum
        if element == 0:
            if RamainSum != 1:
                return 0
            else:
                return 1
        sum = RamainSum + element
        
        heapq.heappush(maxHeap, -element)
    return 1
print(constructTargetArrayMultipleSum([9,3,5]))