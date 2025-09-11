import heapq


def akashDinner(n, k, a, b):
    if len(a) < k:
        return -1
    hsh = []
    heapq.heapify(hsh)
    for i in range(n):
        heapq.heappush(hsh, [b[i], a[i]])
    ans = 0
    visited = set()
    while k > 0 and hsh:
        curr = hsh[0]
        if curr[1] not in visited:
            visited.add(curr[1])
            ans += curr[0]
            heapq.heappop(hsh)
            k -= 1
        else:
            heapq.heappop(hsh)
    if k > 0:
        return -1
    return ans


n = 5
k = 3
a = [1, 1, 2, 2, 1]
b = [1, 1, 0, 3, 5]
print(akashDinner(n, k, a, b))
