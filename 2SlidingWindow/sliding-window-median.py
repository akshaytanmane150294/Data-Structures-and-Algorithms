import heapq
from collections import defaultdict
def slidingwindowmedian(nums, k):
    i = 0
    ans = []
    minheap = []
    maxheap = []
    
    maxcount = 0
    mincount = 0
    
    hsh = defaultdict(int)
    
    # prune delete unecessory
    def pruneDeletetop(heap):
        while heap:
            num = -heap[0] if heap == maxheap else heap[0]
            if hsh[num] > 0:
                hsh[num] -= 1
                heapq.heappop(heap)
            else:
                break
    
    # balance
    def balance():
        nonlocal maxcount, mincount
        
        if maxcount < mincount:
            val = heapq.heappop(minheap)
            heapq.heappush(maxheap, -val)
            mincount -= 1 # minheap ka value pop kr rhe hai to mincount -= 1
            maxcount += 1 # maxcount += 1
            pruneDeletetop(minheap)
            
        elif mincount < maxcount - 1:
            val = -heapq.heappop(maxheap)
            heapq.heappush(minheap, val)
            mincount += 1 # maxheap ka value pop kr rhe hai to maxcount -= 1
            maxcount -= 1
            pruneDeletetop(maxheap)
    
    
    # adding new element
    def insert(num):
        nonlocal maxcount, mincount
        if not maxheap:
            heapq.heappush(maxheap, -num)
            maxcount += 1  # insert ke time me maxheap ka count bad rha hai to  maxcount
            return
        if num > -maxheap[0]:
            heapq.heappush(minheap, num)
            mincount += 1 # insert ke time me minheap ka count bad rha hai to  maxcount
        else:
            heapq.heappush(maxheap, -num)
            maxcount += 1
            
        balance()
    

    # Remove element
    def remove(num):
        nonlocal maxcount, mincount
        hsh[num] += 1
        if num > -maxheap[0]:
            mincount -= 1 # ager minheap se remove
            if minheap and num == minheap[0]:
                pruneDeletetop(minheap)
        else:
            maxcount -= 1 # ager maxheap se remove
            if num == -maxheap[0]:
                pruneDeletetop(maxheap)
                
        balance()
        
        
    # get median
    def getmedian():
        pruneDeletetop(minheap)
        pruneDeletetop(maxheap)
        
        if maxcount > mincount:
            return float(-maxheap[0])
        else:
            return (-maxheap[0] + minheap[0]) / 2
    # # # start from here    
    for i in range(k):  # first window count
        insert(nums[i])
        
    ans.append(getmedian())
    
    for i in range(k, len(nums)): # aage ka first window ke bad n tak
        insert(nums[i])
        remove(nums[i - k]) # window se bahar remove
        ans.append(getmedian())
    return ans
    
print(slidingwindowmedian([1,3,-1,-3,5,3,6,7],3))
            
    