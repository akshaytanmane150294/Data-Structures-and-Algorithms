
import heapq
def kthLargestNumber(nums, k):
    values = [(int(nums[i])) for i in range(len(nums))]
    heapq.heapify(values)
    while len(values) > k:
        heapq.heappop(values)
    return values[0]


nums = ["3", "6", "7", "10"]
k = 4
print(kthLargestNumber(nums, k))
