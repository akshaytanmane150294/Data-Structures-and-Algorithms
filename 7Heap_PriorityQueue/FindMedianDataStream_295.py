import heapq


class MedianFinder:
    def __init__(self):
        self.maxHeap = []
        self.minHeap = []

    def addNum(self, num: int) -> None:
        # self.count += 1
        # if not self.maxHeap:
        #     self.maxHeap.append(num)
        # if num > self.maxHeap[-1]:
        #     self.minHeap.append(num)
        # if len(self.minHeap) > len(self.maxHeap):
        #     self.maxHeap.append(self.minHeap.pop(0))

        heapq.heappush(self.maxHeap, -num)
        heapq.heappush(self.minHeap, -heapq.heappop(self.maxHeap))
        if len(self.minHeap) > len(self.maxHeap):
            heapq.heappush(self.maxHeap, -heapq.heappop(self.minHeap))

    def findMedian(self) -> float:
        if len(self.maxHeap) > len(self.minHeap):
            return -self.maxHeap[0]
        else:
            return (-self.maxHeap[0] + self.minHeap[0])/2


# Your MedianFinder object will be instantiated and called as such:
obj = MedianFinder()
obj.addNum(0)
obj.addNum(1)
obj.addNum(3)
obj.addNum(4)
obj.addNum(5)
obj.addNum(8)
obj.addNum(9)
