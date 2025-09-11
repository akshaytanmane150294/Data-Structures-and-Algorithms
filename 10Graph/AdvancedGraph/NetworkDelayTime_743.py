
# Dijkstra Algo-- it can be directed and undircted weight graph, fine shortest path
# No (-) negative weight allowed

from collections import defaultdict
import heapq


def networkDelayTime(times, n, k):
    adj = defaultdict(list)
    for u, v, w in times:
        adj[u].append((v, w))

    minheap = []
    heapq.heapify(minheap)
    heapq.heappush(minheap, (0, k))

    hsh = {}
    while minheap:
        time, node = heapq.heappop(minheap)
        if node in hsh:
            continue

        hsh[node] = time

        for neighbor, weight in adj[node]:
            if neighbor not in hsh:
                heapq.heappush(minheap, (time+weight, neighbor))

    if len(hsh) == n:
        return max(hsh.values())
    return -1


times = [[2, 1, 1],
         [2, 3, 1],
         [3, 4, 1]]
n = 4
k = 2
print(networkDelayTime(times, n, k))
