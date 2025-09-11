

def validGraphtree(n, edges):
    if not n:
        return True

    adj = {i: [] for i in range(n)}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    visit = set()

    def dfs(node, prev):
        if node in visit:
            return False
        visit.add(node)

        for j in adj[node]:
            if j == prev:
                continue
            if not dfs(j, node):
                return False
        return True
    return dfs(0, -1) and n == len(visit)


print(validGraphtree(5, [[0, 1], [0, 2], [0, 3], [1, 4]]))
