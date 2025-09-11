

# Brute Force Method
# class KthLargest:
# def __init__(self, k=None, nums=None):
#     self.k = k
#     self.nums = nums

# def add(self, val=None):
#     if val is not None:
#         self.nums.append(val)
#     result = sorted(self.nums, reverse=True)
#     return result[self.k-1]


# Using Heap Method
import heapq


class KthLargest:
    def __init__(self, k=None, nums=None):
        self.k = k
        self.nums = nums
        # list form krr krta hai sorted order me Min element top me
        heapq.heapify(self.nums)
        while len(self.nums) > self.k:
            # ye top ke element to remove krta hai
            heapq.heappop(self.nums)

    def add(self, val=None):
        heapq.heappush(self.nums, val)
        if len(self.nums) > self.k:
            heapq.heappop(self.nums)
        return self.nums[0]


obj = KthLargest(3, [4, 5, 8, 2])
print(obj.add(3))

#  return 4
print(obj.add(5))
# return 5
print(obj.add(10))
# return 5
print(obj.add(9))
# return 8
print(obj.add(4))
# return 8
