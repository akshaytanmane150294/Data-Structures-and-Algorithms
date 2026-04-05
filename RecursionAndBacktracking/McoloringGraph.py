
def Mcolor(V,edges,m):
    color = [0]*V
    
    graph = [[0 for _ in range(V)] for _ in range(V)]
    directed = False
    
    for u,v in edges:
        graph[u][v] = 1
        if not directed:
            graph[v][u] = 1
            
    def isPossible(node, V, c):
        for u in range(V):
            if graph[u][node] == 1 and color[u] == c: # checking already color
                return False
        return True
    
    def solve(node, V):
        if node == V: # base cond if node == V
            return True
        for c in range(1,m+1):
            if isPossible(node, V, c):
                color[node] = c  # assigning Color c 
                if solve(node + 1, V):
                    return True  # Assigning next node
                color[node] = 0  # Undo 0 to color node koi bhi valid coloring nahi milti
        return False
    return solve(0,V)    
# print(Mcolor(4,[[0, 1], [1, 3], [2, 3], [3, 0], [0, 2]],3))
print(Mcolor(3,[[0, 1], [1, 2], [0, 2]],2))