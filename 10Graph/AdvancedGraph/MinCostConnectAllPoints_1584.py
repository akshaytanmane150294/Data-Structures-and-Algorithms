
import collections
import heapq


def MinCostConnectAllPoints(points):
    n = len(points)
    adj = collections.defaultdict(list)
    for i in range(n):
        for j in range(i+1, n):
            x1, y1 = points[i][0], points[i][1]
            x2, y2 = points[j][0], points[j][1]
            dist = abs(x1-x2)+abs(y1-y2)
            adj[i].append([dist, j])
            adj[j].append([dist, i])
    minheap = [[0, 0]]
    visit = set()
    res = 0
    while len(visit) < n:
        cost, i = heapq.heappop(minheap)
        if i in visit:
            continue
        res += cost
        visit.add(i)
        for neicost, nei in adj[i]:
            if nei not in visit:
                heapq.heappush(minheap, [neicost, nei])
    return res


points = [[3, 12], [-2, 5], [-4, 1]]
print(MinCostConnectAllPoints(points))
