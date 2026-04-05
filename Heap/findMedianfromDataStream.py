# class MedianFinder:
#     def __init__(self):
#         self.arr = []

#     def addNum(self, num: int) -> None:
#         self.arr.append(num)

#     def findMedian(self) -> float:
#         self.arr.sort()
#         n = len(self.arr)
#         mid = n//2
#         if n % 2 == 0:
#             median = (self.arr[mid-1] + self.arr[mid])/2
#             return median 
#         else:
#             return self.arr[mid]


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()


import heapq
class MedianFinder:
    
    def __init__(self):
        self.low = [] # maxHeap
        self.high = [] # minHeap
        
    def addNum(self,num):
        heapq.heappush(self.low,-num)
        heapq.heappush(self.high, -heapq.heappop(self.low))
        
        if len(self.high) > len(self.low):
            heapq.heappush(self.low, -heapq.heappop(self.high))
    
    def findmedian(self):
        if len(self.low) == len(self.high):
            return (-self.low[0] + self.high[0])/2.0
        else:
            return float(-self.low[0])


obj = MedianFinder()
obj.addNum(1)
obj.addNum(3)
obj.addNum(2)
obj.addNum(4)
print(obj.findmedian())