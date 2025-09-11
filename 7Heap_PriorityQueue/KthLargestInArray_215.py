
import heapq


def KthLargestEleArray(nums, k):
    # Note: Largest Puchega to Hamesha Min-heap lena hai aur
    # Minimun puchega to Max-heap, Baki app samjhdar hai
    heapq.heapify(nums)
    while len(nums) > k:
        heapq.heappop(nums)
    return nums[0]


nums = [3, 2, 1, 5, 6, 4]
k = 2
print(KthLargestEleArray(nums, k))
