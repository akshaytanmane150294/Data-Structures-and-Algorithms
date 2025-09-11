
import heapq


def minimumDeviation(nums):
    minNum = float('inf')
    diffNum = float('inf')
    maxHeap = []
    for i in nums:
        if i % 2 != 0:
            i *= 2
        minNum = min(minNum, i)
        heapq.heappush(maxHeap, -i)
    while maxHeap[0] % 2 == 0:
        maxValue = -heapq.heappop(maxHeap)
        diffNum = min(diffNum, maxValue-minNum)
        minNum = min(minNum, maxValue/2)
        heapq.heappush(maxHeap, -maxValue//2)
    return min(diffNum, abs(maxHeap[0])-minNum)


nums = [4, 1, 5, 20, 3]
print(minimumDeviation(nums))
