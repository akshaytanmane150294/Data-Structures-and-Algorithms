# a > b
import heapq
def KclosestNumber(arr, k, x):
    n = len(arr)
    maxheap = []
    res = []
    for i in range(n):
        heapq.heappush(maxheap, (-(abs(arr[i] -x)), arr[i]))
        if len(maxheap) > k:
            heapq.heappop(maxheap)
        
    while len(maxheap) > 0:
        val = heapq.heappop(maxheap)
        res.append(val[1])
        
    res.sort()
    return res
print(KclosestNumber([1,2,3,4,5],4,3))


# a < b
import heapq
def KclosestNumber(arr, k, x):
    n = len(arr)
    maxheap = []
    res = []
    for i in range(n):
        heapq.heappush(maxheap, (-(abs(arr[i] -x)), -arr[i]))
        if len(maxheap) > k:
            heapq.heappop(maxheap)
        
    while len(maxheap) > 0:
        val = heapq.heappop(maxheap)
        res.append(-val[1])
        
    res.sort()
    return res
print(KclosestNumber([1,2,3,4,5],4,3))