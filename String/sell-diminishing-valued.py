

import heapq
def sellDiminishingValued(inv, order):
    maxHeap = []
    
    for val in inv:
        heapq.heappush(maxHeap, -val)
        
    maxProfit = 0
    sum = 0
    while order:
        count = -heapq.heappop(maxHeap)
        
        while count > 1:
            sum += count
            maxProfit = max(maxProfit, sum)
            count -= 1
            order -= 1
    return maxProfit
print(sellDiminishingValued([2,8,4,10,6], 20))