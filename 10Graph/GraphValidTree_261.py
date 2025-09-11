

def GraphValidTree(n, edges):
    adj = {i: [] for i in range(n)}

    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    visit = set()

    def dfs(node, parent):
        if node in visit:
            return False
        visit.add(node)
        for neighbor in adj[node]:
            if neighbor == parent:
                continue
            if not dfs(neighbor, node):
                return False
        return True
    return dfs(0, -1) and len(visit) == n


n = 5
edges = [[0, 1], [0, 2], [0, 3], [1, 4]]
print(GraphValidTree(n, edges))
