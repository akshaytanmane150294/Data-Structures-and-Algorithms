def shortestPath(graph):
    n = len(graph)
    queue = [(1 << i, i, 0) for i in range(n)]
    visited = set((1 << i, i) for i in range(n))
    
    while queue:
        mask,node, dist = queue.pop(0)
        if mask == (1 << n) -1:
            return dist
        for neighbor in graph[node]:
            new_mask = mask | (1 << neighbor)
            if (new_mask, neighbor) not in visited:
                visited.add((new_mask,neighbor))
                queue.append((new_mask, neighbor, dist+1))

# print(shortestPath([[1,2,3],[0],[0],[0]]))
print(shortestPath([[1],[0,2,4],[1,3,4],[2],[1,2]]))