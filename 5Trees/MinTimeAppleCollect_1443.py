from collections import defaultdict


def DFS(map, curr, parent, hasApple):
    time = 0
    for child in map[curr]:
        if child == parent:
            continue
        time_from_child = DFS(map, child, curr, hasApple)
        if time_from_child > 0 or hasApple[child]:
            time += time_from_child + 2
    return time


def mintimeCollectApple(n, edges, hasApple):
    # Library bhi Use kr skte hai
    # map = defaultdict(list)

    adj = {i: [] for i in range(n)}
    for vec in edges:
        u = vec[0]
        v = vec[1]
        adj[u].append(v)
        adj[v].append(u)
    return DFS(adj, 0, -1, hasApple)


n = 7
edges = [[0, 1], [0, 2], [1, 4], [1, 5], [2, 3], [2, 6]]
hasApple = [False, False, True, False, True, True, False]
print(mintimeCollectApple(n, edges, hasApple))
