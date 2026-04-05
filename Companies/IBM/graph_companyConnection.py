
##### Using Queue + BFS ########
import collections 
from collections import deque
def graphCompanyCollections(nodes,netFrom,netTo,company):
    
    graph = collections.defaultdict(list)
    # hsh = {i: [] for i in range(nodes)}
    for u,v in zip(netFrom,netTo): # ye adjacency list bnata hai [1,2][1,3][2,4]...
        graph[u].append(v)
        graph[v].append(u)
        
    visited = []
    # BFS traversal
    que = deque([company])
    
    while que:
        node = que.popleft()
        if node not in visited:
            visited.append(node)
            for neigh in graph[node]:
                if neigh not in visited:
                    que.append(neigh)
    visited.remove(company)
    return visited
    
network_nodes = 5
network_from = [1, 1, 2, 3, 1]
network_to   = [2, 3, 4, 5, 5]
company = 1 
# print(graphCompanyCollections(network_nodes,network_from,network_to,company))


##### Using Priority Queue(MinHeap) + BFS ########

import heapq
def graphCompanyCollectionspq(network_nodes,network_from,network_to,company):
    graph = collections.defaultdict(list)
    for u,v in zip(network_from, network_to):
        graph[u].append(v)
        graph[v].append(u)
    
    visit = set()
    result = []
    heap = [company]
    while heap:
        node = heapq.heappop(heap)
        if node not in visit:
            visit.add(node)
            if node != company:
                result.append(node)
            for neigh in graph[node]:
                if neigh not in visit:
                    heapq.heappush(heap,neigh)
                    
    return result

network_nodes = 5
network_from = [1, 1, 2, 3, 1]
network_to   = [2, 3, 4, 5, 5]
company = 1 
print(graphCompanyCollectionspq(network_nodes,network_from,network_to,company))