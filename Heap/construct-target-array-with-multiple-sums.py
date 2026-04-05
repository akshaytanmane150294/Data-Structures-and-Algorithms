
import heapq
def Construct_target__multiple_sums(arr):
    n = len(arr)
    sum = 0
    maxHeap = []
    for i in range(n):
        heapq.heappush(maxHeap,-arr[i])
        sum += arr[i]
    
    while -maxHeap[0] != 1:
        maxEle = -heapq.heappop(maxHeap)
        remainSum = sum - maxEle  # Maxele = sum - RemainSum
        
        if remainSum <= 0 or remainSum >= maxEle:
            return 0

        # element = maxEle - remainSum
        element = maxEle % remainSum
        if element == 0:
            if remainSum != 1:
                return 0
            else:
                return 1
        sum = remainSum + element
        heapq.heappush(maxHeap,-element)
    return 1
        
    
    
print(Construct_target__multiple_sums([9,3,5]))