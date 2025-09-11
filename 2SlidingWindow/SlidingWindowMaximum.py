
import heapq
from collections import deque


def SlidingWindowMaximum(arr, X):
    dq = deque()
    result = []
    n = len(arr)
    for i in range(n):
        # Remove indices that are out of the current window
        if dq and dq[0] == i-X:
            dq.popleft()

        # Maintain elements in decreasing order in the deque
        while dq and arr[dq[-1]] < arr[i]:
            dq.pop()
        dq.append(i)

        # Once the window is full, record the maximum element
        if i >= X-1:
            result.append(arr[dq[0]])

    print(' '.join(map(str, result)))


# Approach 1: Priority Queue(Max Heap) Method

def SlidingWindowMaximumSec(arr, X):
    n = len(arr)
    heap = []  # will store (-value, index) to simulate max heap
    result = []
    for i in range(n):
        heapq.heappush(heap, (-arr[i], i))

        if i >= X-1:
            # Ensure the max element is within the current window.
            while heap[0][1] <= i-X:
                heapq.heappop(heap)
            result.append(-heap[0][0])

    print(" ".join(map(str, result)))


X = 3
arr = [4, 3, 2, 1]
SlidingWindowMaximumSec(arr, X)
