
def GraphBipartition(edges):
    graph = [[0 for _ in range(len(edges))] for _ in range(len(edges))]
    
    for u, edge in enumerate(edges):
        for v in edge:
            graph[u][v] = 1
            graph[v][u] = 1
        
    
    color = [0]*len(edges)
    
    def isPossible(node,v,c):
        for u in range(v):
            if graph[u][node] == 1 and color[u] == c:
                return False
        return True
        
    def solve(node,v,m):
        if node == v:
            return True
        for c in range(1,m+1):
            if isPossible(node,v,c):
                color[node] = c
                if solve(node+1,v,m):
                    return True
                color[node] = 0
        return False
    return solve(0,len(edges),2)
print(GraphBipartition([[1,3],[0,2],[1,3],[0,2]]))