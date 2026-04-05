
def detectCycle(node, parent, adjlist, visited):
    visited[node] = 1
    for j in range(len(adjlist[node])):
        if parent == adjlist[node]:
            continue
        
        if visited[adjlist[node][j]] == 1:
            return 1

        if detectCycle(adjlist[node][j], node, adjlist, visited):
            return 1
    return 0
    

def main(v,e,edges):
    
    node = 0
    parent = -1
    visited = [0]*v
    
    adjlist = {i: [] for i in range(v)}
    for u, v in edges:
        adjlist[u].append(v)
        adjlist[v].append(u)
        
    for i in range(v):
        if visited[i] != 1:
            if detectCycle(i, parent, adjlist, visited):
                return 1
    return 0
print(main(4, 4,[[0, 1], [0, 2], [1, 2], [2, 3]]))
