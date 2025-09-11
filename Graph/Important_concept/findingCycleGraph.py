
from collections import defaultdict



def addEdges(graph, edges):
    for u,v in edges:
        graph[u].append(v)
        graph[v].append(u)


def is_cycle_util(node, visited, parent,graph):
    visited[node] = True
    for neighbor in graph[node]:
        if not visited[neighbor]:
            if is_cycle_util(neighbor,visited, node,graph):
                return True
        elif parent != neighbor:
            return True
    return False
    
def is_cycle(graph, edges):
    visited = {i: False for i in graph}
    print(visited)
    for node in graph:
        if not visited[node]:
            if is_cycle_util(node,visited,-1,graph):
                return True
    return False
            

graph = defaultdict(list)
edges =[[0,1],[1,2],[2,0]]
print(addEdges(graph, edges))
print(is_cycle(graph, edges))