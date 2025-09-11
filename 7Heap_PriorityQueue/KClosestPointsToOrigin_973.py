

import heapq


def kClosest(points, k):
    queue = []
    for arr in points:
        val = arr[0]*arr[0] + arr[1]*arr[1]
        queue.append([-val, arr])
    heapq.heapify(queue)  # Maxheap
    while len(queue) > k:
        heapq.heappop(queue)
    result = []
    for i in queue:
        result.append(i[1])
    return result


points = [[3, 3], [5, -1], [-2, 4]]
k = 2
print(kClosest(points, k))
