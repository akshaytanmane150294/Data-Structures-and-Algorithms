# def maxSlidingWindow(nums, k):
#     size = len(nums)
#     hsh = []
#     maxCount = 0
#     i = 0
#     if size == 0:
#         return []
#     for j in range(size):
#         if (j >= k-1):
#             maxCount = max(maxCount, max(nums[i:i+k]))
#             hsh.append(maxCount)
#             i += 1
#     return hsh


# # nums = [1, 3, -1, -3, 5, 3, 6, 7]
# # k = 3
# nums = [1, -1]
# k = 1
# print(maxSlidingWindow(nums, k))

from collections import deque


def maxSlidingWindow(nums, k):
    size = len(nums)
    deq = deque()  # Isme index number put karenge
    result = []
    # deque_first = deq[0]
    # deque_last = deq[-1]
    for i in range(size):

        # Remove indices that are out of the current window
        while (deq and deq[0] <= i-k):
            deq.popleft()

        # Maintain elements in decreasing order in the deque
        while (deq and nums[i] > nums[deq[-1]]):
            deq.pop()

        deq.append(i)
        # Once the window is full, record the maximum element
        if (i >= k-1):
            result.append(nums[deq[0]])
    return result


# nums = [1, 3, -1, -3, 5, 3, 6, 7]
# k = 3
nums = [8, 7, 6, 9]
k = 2
print(maxSlidingWindow(nums, k))
