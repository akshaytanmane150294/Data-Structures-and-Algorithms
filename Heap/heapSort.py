import heapq
def sortArray(nums):    
    n = len(nums)
    ans = [0]*n

    maxheap = []
    for val in nums:
        heapq.heappush(maxheap,-val)
    
    for i in range(n-1, -1, -1):
        ans[i] = -(heapq.heappop(maxheap))
    return ans
print(sortArray([5,2,3,1]))