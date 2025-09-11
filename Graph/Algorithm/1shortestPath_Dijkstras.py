import heapq
from collections import defaultdict
def shortestPathDijkstra(V, E ,edges):
    adj = {i:[] for i in range(1,V+1)}
    adjDefault = defaultdict(list)
    print(adj)
    print(adjDefault)
    for u, v, w in edges:
        adj[u].append((v, w))  
        adj[v].append((u, w))
    
    # Priority queue (min-heap) for Dijkstra's algorithm
    priorityQueue = []
    heapq.heappush(priorityQueue,(0, 1)) # (distance, node)
    
    # Distance array and parent array initialization
    dist = [float('inf')] * (V + 1)
    parent = list(range(V + 1))
    dist[1] = 0
    
    while priorityQueue: 
        currDist, node = heapq.heappop(priorityQueue)
        if currDist > dist[node]:
            continue
        
        for neighbor, edge_weight in adj[node]:
            if dist[node] + edge_weight < dist[neighbor]:
                dist[neighbor] = dist[node] + edge_weight
                heapq.heappush(priorityQueue,(dist[neighbor],neighbor))
                parent[neighbor] = node
    
    if dist[node] == float('inf'):
        return [-1]

    path = []
    node = V
    while node != parent[node]:
        path.append(node)
        node = parent[node]
    path.append(1)
    path.reverse()
    return path


V = 5
E = 6
edges = [[1,2,2], [2,5,5], [2,3,4], [1,4,1],[4,3,3],[3,5,1]]
print(shortestPathDijkstra(V,E,edges))