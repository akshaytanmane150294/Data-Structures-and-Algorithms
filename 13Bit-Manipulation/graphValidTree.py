
from collections import deque


def dfsCycleDetect(node, parent, adjlist, visited):
    visited[node] = 1

    for j in range(len(adjlist[node])):
        if parent == adjlist[node][j]:
            continue
        if visited[adjlist[node][j]] == 1:
            return 1
        if dfsCycleDetect(adjlist[node][j], node, adjlist, visited):
            return 1
    return 0


def bfsdetect(node, parent, adjlist, visited):
    queue = deque()
    queue.append((node, parent))
    visited[node] = 1

    while queue:
        node, parent = queue.popleft()

        for j in range(len(adjlist[node])):
            if parent == adjlist[node][j]:
                continue
            if visited[adjlist[node][j]] == 1:
                return 1
            visited[adjlist[node][j]] = 1
            queue.append((adjlist[node][j], node))
    return 0


def graphValidTree(n, m, edges):
    # Tree condition edges == m == n-1
    # nhi to run nhi hoga
    if m != n-1:
        return 0

    adlist = {i: [] for i in range(n)}
    for u, v in edges:
        adlist[u].append(v)
        adlist[v].append(u)
    visited = [0]*n
    parent = -1
    for i in range(n):
        if visited[i] != 1:
            if bfsdetect(i, parent, adlist, visited):
                return 0
    return 1


print(graphValidTree(5, [[0, 1], [0, 2], [0, 3], [1, 4]]))
