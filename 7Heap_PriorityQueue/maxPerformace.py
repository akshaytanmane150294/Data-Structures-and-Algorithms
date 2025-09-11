import heapq


def maxPerformance(n, speed, efficiency, k):
    a = speed
    b = efficiency
    if len(a) < k:
        return -1
    hsh = []
    heapq.heapify(hsh)
    for i in range(n):
        heapq.heappush(hsh, [b[i], a[i]])
    ans = 0
    visited = set()
    maxPer = 0
    while k > 0 and hsh:
        curr = hsh[0]
        if curr[1] not in visited:
            visited.add(curr[1])
            ans += curr[0]

            heapq.heappop(hsh)
            maxPer = max(maxPer, *curr[1])
            k -= 1
        else:
            heapq.heappop(hsh)

    if k > 0:
        return -1
    return ans


n = 6,
speed = [2, 10, 3, 1, 5, 8]
efficiency = [5, 4, 3, 9, 7, 2]
k = 2
maxPerformance(n, speed, efficiency, k)
