
import heapq
def Addvalue(num, maxHeap, minHeap):
    # rightside == 0 insert val
    if len(maxHeap) == 0:
        heapq.heappush(maxHeap, -num)
        return
    
    if num > -(maxHeap[0]): # maxHeap ka top
        heapq.heappush(minHeap, num)
    else:    
        heapq.heappush(maxHeap, -num)
       
    # Rightside > leftside 
    if len(minHeap) > len(maxHeap):
        val = heapq.heappop(minHeap)
        heapq.heappush(maxHeap, -val)
    else:
        # Rightside < leftside-1
        if len(minHeap) < len(maxHeap)-1:
            val = -heapq.heappop(maxHeap)
            heapq.heappush(minHeap, val)
            
def findMedian(maxHeap, minHeap):
    
    if len(maxHeap) > len(minHeap):
        return maxHeap[0]
    else:
        first = -heapq.heappop(maxHeap)
        second = heapq.heappop(minHeap)
        ans = (first + second)//2
        return ans

def findMedianStream(arr):
    maxHeap = []
    minHeap = []
    
    for num in arr:
        Addvalue(num, maxHeap, minHeap)
    return findMedian(maxHeap, minHeap)

# print(findMedianStream([5, 15, 1, 3, 2, 8]))


# Using Insert sort
def findMedianStreamInsertion(arr):
    res = []
    res.append(float(arr[0]))
    
    for i in range(1, len(arr)):
        j = i - 1
        num = arr[i]
        while j >= 0 and arr[j] > num:
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = num
        length = i+1
        
        if length % 2 != 0:
            median = arr[length//2]
        else:
            median = (arr[(length//2)-1] + arr[length//2])//2.0
        res.append(median)
    return res
print(findMedianStreamInsertion([5, 15, 1, 3, 2, 8]))