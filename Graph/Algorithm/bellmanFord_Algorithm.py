# bellman ford algorithm - Basically this algo solves shortest path and 
# use to solve which graph has solve minus(-) weight edges, 
# Dijkstras does not solve it.




def bellManFord(v,s,edges):
    dist = [float('inf')] * v  #float('inf') = infinite
    dist[s] = 0
    for _ in range(v-1):
        for u, v, wt in edges:
            if dist[u] != float('inf') and dist[u] + wt < dist[v]:
                dist[v] = dist[u]+ wt
    
    for u, v, wt in edges:
        if dist[u] != float('inf') and dist[u]+ wt< dist[v]:
            return [-1]
    
    return dist


v = 6
s = 0
edges = [
    [3,2,6],
    [5,3,1],
    [0,1,5],
    [1,5,-3],
    [1,2,-2],
    [3,4,-2],
    [2,4,3]
]
dist = bellManFord(v,s,edges)

for d in dist:
    print(d, end=' ')
print()
